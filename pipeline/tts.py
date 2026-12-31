#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
tts.py - lesson markdown -> speakable text -> engine WAV -> loudness-normalized MP3.

    python3 tts.py                      # every written lesson that lacks current audio (default voice)
    python3 tts.py economics            # one subject
    python3 tts.py --only <lesson key>  # one lesson (repeatable)
    python3 tts.py --modules 1-2        # only modules 1 and 2 of each subject
    python3 tts.py --force              # re-render even if audio is current
    python3 tts.py --voice john         # a voice id from pipeline/voices.json (a model name also works)
    python3 tts.py --limit 40           # stop after 40 lessons (resume by running again)
    python3 tts.py voices               # list the registry and how many recordings each voice has
    python3 tts.py speak <file.md>      # print the speakable text (debugging; --voice picks the normaliser)

Voices live in pipeline/voices.json (CONTRACT v4): each names an engine, a model, pacing and
encoding. Output: <SM_AUDIO_ROOT>/<voice id>/<subject>/<module>/<lesson>.mp3 plus a sidecar
<lesson>.json {durationSec, voice, textSha256, words}. Audio is "current" when the sidecar's
textSha256 and voice match, so editing a lesson re-renders only that lesson, for that voice.

Exactly one engine worker process runs at a time (ENGINES below; each worker speaks the JSON-lines
protocol documented in piper_worker.py). Stops before free disk would fall under 9 GB.
"""
import argparse
import collections
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
import wave

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from subjects import BUILD, CONTENT, LOGS, SUBJECTS  # noqa: E402
import asr_check  # noqa: E402
from levels import leaf_groups  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
VANAVOICE = os.path.expanduser("~/Library/Application Support/VanaVoice/engine")
VOICES = os.environ.get("SM_VOICES_DIR") or os.path.join(BUILD, "voices")     # model files, never in git
VOICES_FILE = os.environ.get("SM_VOICES_FILE") or os.path.join(HERE, "voices.json")
# One folder per voice id under the audio root (CONTRACT v4). Before v4 the root itself held John's files.
AUDIO_ROOT = os.environ.get("SM_AUDIO_ROOT") or os.path.join(BUILD, "audio")
TMP = os.environ.get("SM_TMP_DIR") or os.path.join(BUILD, "tmp")
LOGS = os.environ.get("SM_LOGS_DIR") or LOGS   # keeps a side render's log out of the main BUILD/logs
LENGTH_SCALE = 1.15   # Piper John's pace, part of his v1 freshness hash; other voices set pace in voices.json
SENTENCE_SILENCE = 0.30
PAUSE_TITLE, PAUSE_PARA, PAUSE_KEY_HEAD, PAUSE_BULLET, PAUSE_END = 1.0, 0.65, 0.6, 0.55, 1.0
MIN_FREE_GB = float(os.environ.get("SM_MIN_FREE_GB", "9.0"))
# A courtesy for a shared machine: while a process matching this pgrep -f pattern runs (a game, a
# video export), the render waits and checks again every minute. Empty = never wait.
YIELD_TO = os.environ.get("SM_YIELD_TO", "")
DEFAULT_ENCODE = {"sampleRate": 24000, "bitrate": "56k",
                  "filter": "loudnorm=I=-19:TP=-2.0:LRA=11,alimiter=limit=0.8:level=false"}
VOICE_ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VOICE_TAG = re.compile(r"^[a-z0-9]+:[A-Za-z0-9_.-]{1,64}$")
PUBLISHED_STATUSES = ("active", "legacy")
LOG = None

# ---------------------------------------------------------------- engines
# Each engine is a worker script run under that engine's own Python (kept outside the repo, in a
# venv named by an environment variable), fed one JSON job per line; see piper_worker.py for the
# protocol. `argv(cfg)` returns the worker's command-line arguments for a voices.json entry.
ENGINES = {
    "piper": {
        "python": lambda: os.environ.get("SM_PIPER_PYTHON") or os.path.join(VANAVOICE, "bin", "python3"),
        "worker": "piper_worker.py",
        "argv": lambda cfg: [os.path.join(VOICES, cfg["model"] + ".onnx"),
                             str(cfg.get("settings", {}).get("lengthScale", 1.0)),
                             str(cfg.get("settings", {}).get("sentenceSilence", SENTENCE_SILENCE))],
        "needs": lambda cfg: [os.path.join(VOICES, cfg["model"] + ".onnx")],
    },
    # Phonon 31m (Gradium, Apache-2.0) through the ptts runtime; see phonon_worker.py and docs/VOICE.md.
    # The model and the voice download from Hugging Face on first use (set HF_HOME to keep them in
    # the build workspace). `runtime` (device, threads, seed) is not part of the freshness hash.
    "phonon": {
        "python": lambda: os.environ.get("SM_PHONON_PYTHON") or os.path.join(BUILD, "venvs", "ptts", "bin", "python"),
        "worker": "phonon_worker.py",
        "argv": lambda cfg: [cfg["settings"]["repo"], cfg["settings"]["voice"],
                             os.environ.get("SM_PHONON_DEVICE") or cfg.get("runtime", {}).get("device", "cpu"),
                             cfg["settings"].get("quant", "f32"), str(cfg.get("runtime", {}).get("threads", 4)),
                             str(cfg["settings"].get("temperature", 0.3)), str(base_seed(cfg)),
                             cfg["settings"].get("lang", "en"), str(cfg["settings"].get("cfgCoef", "none")),
                             cfg["settings"].get("rewrites", "none")],
        "needs": lambda cfg: [],
    },
}


def base_seed(cfg):
    return int(cfg.get("runtime", {}).get("seed", 20261129))


def load_voices(path=None):
    """The registry as a list, in preference order. Raises SystemExit on a malformed registry."""
    with open(path or VOICES_FILE, encoding="utf-8") as f:
        reg = json.load(f)
    voices = reg.get("voices") if isinstance(reg, dict) else None
    if reg.get("version") != 1 or not isinstance(voices, list) or not voices:
        raise SystemExit(f"{path or VOICES_FILE}: needs version 1 and a non-empty voices list")
    seen, tags, prefixes = set(), set(), set()
    for v in voices:
        vid = v.get("id")
        if not isinstance(vid, str) or not VOICE_ID.match(vid) or len(vid) > 32 or vid in seen:
            raise SystemExit(f"voices.json: bad or duplicate voice id {vid!r}")
        seen.add(vid)
        for f in ("engine", "model", "name", "status"):
            if not isinstance(v.get(f), str) or not v[f]:
                raise SystemExit(f"voices.json: voice {vid} needs {f}")
        if v["status"] not in PUBLISHED_STATUSES + ("candidate",):
            raise SystemExit(f"voices.json: voice {vid} status must be active, legacy or candidate")
        tag = voice_tag(v)
        if not VOICE_TAG.match(tag) or tag in tags:
            raise SystemExit(f"voices.json: voice {vid} has a bad or duplicate engine:model tag {tag!r}")
        tags.add(tag)
        pre = site_prefix(v)
        if not re.match(r"^audio/([a-z0-9-]+/)*$", pre) or pre in prefixes:
            raise SystemExit(f"voices.json: voice {vid} has a bad or duplicate sitePrefix {pre!r}")
        prefixes.add(pre)
    return voices


def voice_tag(cfg):
    """The engine-qualified id written to sidecars and lesson JSON, e.g. piper:en_US-john-medium."""
    return f"{cfg['engine']}:{cfg['model']}"


def site_prefix(cfg):
    """Where a voice's recordings sit in the built site: audio/v/<id>/ unless the registry says otherwise."""
    return cfg.get("sitePrefix") or f"audio/v/{cfg['id']}/"


def find_voice(name, voices=None):
    """A registry entry by id, by model, or by engine:model tag."""
    voices = voices or load_voices()
    for v in voices:
        if name in (v["id"], v["model"], voice_tag(v)):
            return v
    raise SystemExit(f"unknown voice {name!r}; known: {', '.join(v['id'] for v in voices)}")


def default_voice(voices=None):
    """The first active voice: the one new pages are rendered with."""
    voices = voices or load_voices()
    return next((v for v in voices if v["status"] == "active"), voices[0])


def audio_dir(cfg):
    return os.path.join(AUDIO_ROOT, cfg["id"])


def text_hash(cfg, segs):
    """Freshness hash of a recording: changes when the speakable text or anything audible about the voice does."""
    if cfg.get("hash") == "v1":   # Piper recordings made before v4; must stay byte-identical
        scale = cfg.get("settings", {}).get("lengthScale", LENGTH_SCALE)
        return hashlib.sha256(json.dumps([cfg["model"], scale, segs]).encode()).hexdigest()
    basis = ["v2", cfg["engine"], cfg["model"], cfg.get("settings", {}), encode_settings(cfg),
             cfg.get("normaliser", 1), segs]
    return hashlib.sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()


def encode_settings(cfg):
    return {**DEFAULT_ENCODE, **(cfg.get("encode") or {})}


def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    if LOG:
        with open(LOG, "a") as f:
            f.write(line + "\n")


# ---------------------------------------------------------------- text normalisation for the ear
ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
ORD = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth",
       "twelve": "twelfth"}


def two(n):
    if n < 20:
        return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")


def year_words(y):
    """1453 -> fourteen fifty-three; 1900 -> nineteen hundred; 1905 -> nineteen oh five; 2008 -> two thousand eight."""
    if 2000 <= y <= 2009:
        return "two thousand" + (" " + ONES[y - 2000] if y > 2000 else "")
    hi, lo = divmod(y, 100)
    if lo == 0:
        return two(hi) + " hundred"
    if lo < 10:
        return two(hi) + " oh " + ONES[lo]
    return two(hi) + " " + two(lo)


def plural_decade(w):
    # "nineteen ninety" -> "nineteen nineties"; "eighteen hundred" -> "eighteen hundreds"
    if w.endswith("y"):
        return w[:-1] + "ies"
    return w + "s"


ROMAN = {"II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12,
         "XIII": 13, "XIV": 14, "XV": 15, "XVI": 16, "XXIII": 23}
CARDINAL_BEFORE_ROMAN = {"War", "Vatican", "Phase", "Part", "Volume", "Book", "Chapter", "Act", "Type", "Photosystem",
                        "Polymerase", "Meiosis", "Complex"}


def ordinal(n):
    w = two(n)
    last = w.split("-")[-1]
    if last in ORD:
        o = ORD[last]
    elif last.endswith("y"):
        o = last[:-1] + "ieth"
    else:
        o = last + "th"
    return "-".join(w.split("-")[:-1] + [o])


ACRONYM_WORDS = {"NATO", "NASA", "UNESCO", "UNICEF", "OPEC", "AIDS", "ASEAN", "NAFTA", "FIFA", "SARS", "COVID",
                 "LASER", "RADAR", "SCUBA", "UNIX", "GATT", "OSHA", "FEMA", "ISIS", "SWAT", "AWOL", "OK", "I",
                 "A", "YHWH", "SPQR"}
ABBREV = [
    (r"\be\.g\.,?", "for example,"), (r"\bi\.e\.,?", "that is,"), (r"\betc\.", "and so on."),
    (r"\bvs\.?(?=\s)", "versus"), (r"\bcf\.", "compare"), (r"\bca\.\s?(?=\d)", "about "), (r"\bc\.\s(?=\d)", "about "),
    (r"\bDr\.", "Doctor"), (r"\bMr\.", "Mister"), (r"\bMrs\.", "Missus"), (r"\bSt\.(?=\s[A-Z])", "Saint"),
    (r"\bMt\.(?=\s[A-Z])", "Mount"), (r"\bU\.S\.A\.", "U S A"), (r"\bU\.S\.", "U S"), (r"\bU\.K\.", "U K"),
    (r"\bWorld War I\b", "World War One"), (r"\bVatican I\b", "Vatican One"),
    (r"\b(Elizabeth|Charles|James|Henry|Peter|Catherine|Napoleon|Francis|Frederick|Louis|William|Mary|Edward|George|"
     r"Richard|Philip|Alexander|Nicholas|Leo|Gregory|Innocent|Clement|Urban|Pius|John|Paul|Darius|Xerxes|Ferdinand|"
     r"Isabella|Selim|Suleiman|Mehmed|Chandragupta|Constantine|Justinian|Otto|Cyrus|Artaxerxes|Ramesses) I\b(?!')",
     r"\1 the First"),
    (r"\bA\.D\.", "A D"), (r"\bB\.C\.E\.", "B C E"), (r"\bB\.C\.", "B C"), (r"\bC\.E\.", "C E"),
]


# Respellings applied only by normaliser profile 2 and later (voices rendered from v4 on), so the
# frozen profile 1 keeps every pre-v4 recording current. Each entry is (regex, replacement) and is
# added only after a recording of the word was checked by ear or by speech recognition (docs/VOICE.md).
RESPELL = {2: []}

# Respellings for one subject only, applied after RESPELL when normalise() is given that subject's id.
# They are kept out of RESPELL because the freshness hash (text_hash) covers the normalised text: a
# global entry for "logos" or "theos" would make every published philosophy or biblical studies
# recording stale. Plain lowercase syllables separated by spaces (no capitals, which a voice may spell
# out letter by letter); checked by synthesis and speech recognition as docs/VOICE.md describes.
#
# Koine Greek: Erasmian values as module m01 teaches them (eta "ay", epsilon "eh", omega "oh", alpha
# "ah", iota "ee", upsilon "oo", ai "eye", ei "ay", oi "oy", ou "oo", au "ow", eu "ew", chi "k").
# KOINE_GREEK_CONTEXT handles transliterations that are also English words (he, to, me, en, an,
# phone, ton...): each matches only where the lesson is quoting Greek. It runs first, on the plain
# transliteration. KOINE_GREEK_WORDS then respells words that are Greek wherever they occur in the
# subject. Left as written because the voice already reads them acceptably: eimi, kai, mou, logos,
# lego, echo, gar, ho, men, ek and the preposition en.
KOINE_GREEK_CONTEXT = [
    # the article: he (eta) "hay", to "toh", te (eta) "tay", ten "tayn", ta "tah", ton "tawn"
    (r"\b[Hh]e(?= (?:hemera|phone|asthenes|sarx|lusasa|graphousa)\b)", "hay"),
    (r"(?<=\barticle )he\b|(?<=\barticle, )he\b(?=\.)", "hay"),
    (r"\bho for masculine, he,", "ho for masculine, hay,"),
    (r"\bhos, he, ho\b", "hos, hay, ho"),
    (r"\b[Tt]o(?= (?:lusan|graphon|kurio)\b)|\bto(?=, spelled tau omicron)|(?<=\barticle )to(?= plus\b)", "toh"),
    (r"\bte(?= phone\b)|(?<=\barticle )te\b", "tay"),
    (r"\bte(?= for (?:the )?second person)", "teh"),
    (r"\bten(?= phonen\b)", "tayn"),
    (r"\bta(?= rhemata\b)", "tah"),
    (r"\b[Tt]on(?= (?:logon|desmon|theon|angelon)\b)", "tawn"),
    # the secondary middle endings in m07 (men here is -men with eta)
    (r"\bmen, so, to, metha, sthe, or nto\b", "mayn, soh, toh, meh thah, stheh, or n toh"),
    (r"\bmai, sai, and tai\b", "my, sigh, and tie"),
    # me (eta) "may" before the word it negates; me (epsilon) "meh" as the pronoun
    (r"\b[Mm]e(?= (?:phobou|oun|genoito|thaumases|dipsesei)\b)", "may"),
    (r"\bou me\b", "oo may"),
    (r"\beme or me\b", "eh meh or meh"),
    (r"(?<=\baccusative is )se\b", "seh"),
    # the verb en (eta nu, "was") "ayn"; the preposition en stays
    (r"\b(En arche) en(?= ho logos\b)", r"\1 ayn"),
    (r"(?<=\blogos )en(?= pros\b)|(?<=\btheos )en(?= ho logos\b)|\b[Ee]n(?= legon\b)", "ayn"),
    (r"(?<=\bwas is )en\b|(?<=\bThe verb )en\b|(?<=\bimperfect )en\b|(?<=\bsingular )en\b", "ayn"),
    (r"(?<=\bauxiliary )en\b|(?<=\bauxiliary to )en\b", "ayn"),
    # the particle an "ahn"; pan, sun, nun, ego, es, poll, phone, the long and short o of two participles
    (r"(?<=\bparticle )an\b|(?<=\bhos )an\b|(?<=\bei and )an\b|(?<=\bverb with )an\b(?=\.)", "ahn"),
    (r"(?<=\bpasa, )pan\b|(?<=\bneuter form, )pan\b", "pahn"),
    (r"(?<=\ben and )sun\b|\bsun(?=, spelled sigma)", "soon"),
    (r"(?<=\bara )nun\b", "noon"),
    (r"\bdi(?= autou\b)", "dee"),
    (r"\bego(?= eimi\b)|(?<=\bsuch as )ego\b|(?<=\bnominative is )ego\b|(?<=\buse of )ego\b", "eh goh"),
    (r"(?<=\bends in )es(?= for the neuter)|(?<=\bthe )es(?= pattern)", "ess"),
    (r"(?<=\bstem )poll\b", "pol"),
    (r"(?<=\bgenitive plural )on\b", "ohn"),
    (r"(?<=\b(?:he|te|is) )phone\b|(?<=\blike )phone\b", "foh nay"),
    (r"\blabon(?= with a short o)|(?<=\blabousa, and )labon\b", "lah bon"),
    (r"(?<=\bneuter )luon\b", "loo on"),
    (r"\bluomen(?= spelled with omega)", "loo oh men"),
    # Koine modules 1 to 4 as rewritten 2026-12-30: syllables spoken one at a time, the article
    # before nouns met there, and stems that are also English words (kale, lip, ap, di, ti, mi)
    (r"\ban, thro, pos\b", "ahn, throh, poss"),
    (r"\bPos(?= is the ultima)", "Poss"), (r"\bthro(?= the penult)", "throh"),
    (r"(?<=the penult, )an(?= the antepenult)", "ahn"), (r"(?<=\bultima )pos\b", "poss"),
    (r"\bdi, kai, o, su, ne\b", "dee, kye, o, soo, nay"),
    (r"(?<=\barticle )ton\b", "tawn"),
    (r"\bmi(?= verbs?\b)", "mee"),
    (r"\bbegins di, and tithemi begins ti\b", "begins dee, and tithemi begins tee"),
    (r"\bap(?=, then the augment)", "ahp"), (r"\bAp, e, steil, an:", "Ahp, eh, stayl, ahn:"),
    (r"(?<=\blepta )duo\b", "doo oh"),
    (r"(?<=\bstem is )kale\b", "kah leh"),
    (r"(?<=\bstem is )lip\b|(?<=\bthe stem )lip\b", "leep"),
    (r"\bpi, steu and o\b", "pee, stew and oh"),
    # Koine modules 5 to 8 as rewritten 2026-12-30: Greek words that are also English words, in
    # the phrases those lessons use them
    (r"\b[Tt]on(?= (?:anthropon|modion)\b)", "tawn"),
    (r"\bten(?= aletheian\b)", "tayn"),
    (r"\bto(?= (?:sabbaton|onoma|pempsanti)\b)|\bto(?= for a thing)|(?<=dative article )to\b|(?<=\bso, )to(?=, metha)", "toh"),
    (r"\bhe(?= for a woman)", "hay"),
    (r"(?<=\bdikaios )on\b|(?<=\bkaiper )on\b|\bon(?=, spelled omega nu)", "ohn"),
    (r"(?<=\bpempsanti )me\b|(?<=\bpempsas )me\b|(?<=\beme or )me\b|(?<=\beme, or )me\b", "meh"),
    (r"\bme(?= ekluomenoi\b)|(?<=\bwith )me(?=, not)", "may"),
    (r"(?<=\bsoi, )se\b|(?<=\baccusative is )se\b", "seh"),
    (r"(?<=\bLatin )se\b", "say"),
    (r"\b[Ee]n(?= (?:gar didaskon|didaskon)\b)|(?<=\bimperfect )en\b", "ayn"),
    (r"\bdi(?= autou\b)|(?<=\bex, )di(?= and\b)|\bdi(?= is dia\b)", "dee"),
    (r"(?<![Tt]he )\b[Ss]un\b", "soon"),
    (r"(?<=\bpas and )pan\b|(?<=\bneuter )pan\b|(?<=\bpasa, )pan\b", "pahn"),
    (r"(?<=\bthe stem )id\b|(?<=\bhas the stem )id\b", "eed"),
    (r"(?<=\bprefix )par\b", "pahr"),
    (r"\bago(?=, I lead)", "ah goh"),
    # added 2026-12-30 for the rewritten modules 9 to 12
    (r"\b[Mm]e(?= (?:tarassestho|mou|phobou|nomisete|apolontai|apoletai|genoito|tis|su|pepisteuken|phthasomen|dia|with the)\b)|(?<=\bnegative )me\b|(?<=\bhina )me\b|(?<=\bean )me\b|(?<=\bEan )me\b|(?<=\bhoti )me\b|(?<=\bou )me\b|(?<=\bOu )me\b|(?<=\buses )me\b|(?<=\bThe )me\b|(?<=\bby )me\b|(?<=\bwhile )me\b|(?<=\bshowed )me\b|(?<=\bexplain )me\b|(?<=\bso )me\b|(?<=\bOu and )me\b|(?<=\bprohibition with )me\b|(?<=\bhina with )me\b|(?<=\bWith )me(?=, the negative)|(?<=\bstatements and )me\b|\bMe(?= (?:negates|with|tells|makes|su)\b)", "may"),
    (r"(?<=\bparticle )an\b|(?<=\bhos )an\b|(?<=\bheos )an\b|(?<=\bhosa )an\b|(?<=\bti )an\b|(?<=\bouk )an\b|(?<=\bcombines with )an\b|(?<=\bin place of )an\b|(?<=\bjoined with )an\b|(?<=\boptative with )an\b|(?<=\busually has )an\b|(?<=\bhas )an(?= with the optative)|(?<=\blook for )an(?= in the main)|(?<=\bindicatives and )an\b|(?<=\bindicative and )an(?= in the apodosis)|(?<=\bclauses with )an(?= or ean)", "ahn"),
    (r"(?<=\barche )en(?= ho logos)|(?<=\bho )en(?= ap arches)|(?<=\blogos )en(?= pros)|(?<=\btheos )en(?= ho logos)|(?<=\bsecond )en(?=, with eta)|(?<=\bverb )en\b|(?<=\bused )en(?=, the imperfect)|(?<=\bsays )en(?=, was)|(?<=\bparse )en(?= and egeneto)|(?<=\bcontrasts )en(?=, was)|(?<=\busing )en(?=, was)", "ayn"),
    (r"\bhe(?= (?:kardia|ampelos|alethine|koine)\b)|(?<=\bhos, )he(?=, ho)|(?<=\bbreathing, )he(?=, hoi)", "hay"),
    (r"\bten(?= (?:basileian|doxan|pistin)\b)", "tayn"),
    (r"\bton(?= (?:theon|naon|ochlon|Iakob|kosmon|huion|monogene)\b)|\bton(?= becomes hon)", "tawn"),
    (r"\b[Tt]o(?= (?:thelema|klema|pur|kratisto|Esaia|prophete)\b)", "toh"),
    (r"(?<=\bIoudaios )on\b", "ohn"), (r"\bpar(?= emou\b)", "pahr"), (r"\ball(?= eche\b)", "ahl"),
    (r"(?<=\b[Hh]o )ti\b", "tee"), (r"(?<=\ben )te(?= diaspora)", "tay"), (r"(?<=\baccusative, )ha\b", "hah"),
]
KOINE_GREEK_WORDS = {
    "agapa": "ah gah pah", "agapao": "ah gah pah oh", "agapas": "ah gah pahs", "agapate": "ah gah pah teh",
    "agape": "ah gah pay", "agapo": "ah gah poh", "agapomen": "ah gah poh men", "agaposi": "ah gah poh see",
    "agathe": "ah gah thay", "agathon": "ah gah thon", "agathos": "ah gah thoss", "aionios": "eye oh nee oss",
    "akousantes": "ah koo sahn tess", "akousas": "ah koo sahs", "aletheia": "ah lay thay ah",
    "alethes": "ah lay thays", "alla": "ahl lah", "allelois": "ahl lay loys", "allelon": "ahl lay lohn",
    "allelous": "ahl lay loos", "ana": "ah nah", "anaginosko": "ah nah ghee nohs koh", "andros": "ahn dross",
    "aner": "ah nayr", "angelos": "ahng gheh loss", "anothen": "ah noh then", "anthropo": "ahn throh poh",
    "anthropoi": "ahn throh poy", "anthropon": "ahn throh pon", "anthropos": "ahn throh poss",
    "anthropou": "ahn throh poo", "aoristos": "ah o rees toss", "apekrithen": "ah peh kree thayn",
    "apelthen": "ah payl then", "apelthontos": "ah pel thon toss", "aperchomai": "ah per ko my",
    "aphron": "ah frohn", "apo": "ah po", "apokrinomai": "ah po kree no my", "ara": "ah rah", "arche": "ahr kay",
    "asthenes": "ahs theh nays", "auton": "ow tawn", "autos": "ow toss", "autou": "ow too", "autous": "ow toos",
    "ballo": "bahl loh", "baptizetai": "bahp tee zeh tie", "baptizo": "bahp tee zoh", "baptizon": "bahp tee zohn",
    "choris": "koh rees", "Christo": "krees toh", "Christos": "krees toss", "de": "deh", "delo": "day loh",
    "deloi": "day loy", "delois": "day loys", "deloo": "day lo oh", "deloumen": "day loo men",
    "delousi": "day loo see", "deloute": "day loo teh", "desmon": "des mon", "dia": "dee ah", "didask": "dee dahsk",
    "didasko": "dee dahs koh", "didomi": "dee doh mee", "dikaiosune": "dee kye o soo nay", "dioko": "dee oh koh",
    "dioxo": "dee ohk soh", "dipsao": "deep sah oh", "dipsesei": "deep say say", "dora": "doh rah",
    "doron": "doh ron", "dos": "doss", "dunamai": "doo nah my", "dunasthe": "doo nahs theh", "ean": "eh ahn",
    "ebalon": "eh bah lon", "eche": "eh kay", "echei": "eh kay", "edidaske": "eh dee dahs keh",
    "edoken": "eh doh ken", "egapesen": "ay gah pay sen", "egeneto": "eh gheh neh toh",
    "egenomen": "eh gheh no mayn", "egraphen": "eh grah fayn", "ei": "ay", "eie": "ay ay", "eis": "ays",
    "eiserchomai": "ays er ko my", "ekballo": "ek bahl loh", "ekeinos": "eh kay noss", "ekrina": "eh kree nah",
    "elipon": "eh lee pon", "elpidos": "el pee doss", "elpis": "el pees", "elthe": "el theh", "elthon": "ayl thon",
    "elu": "eh loo", "eluon": "eh loo on", "elusa": "eh loo sah", "elusamen": "eh loo sah men",
    "elusan": "eh loo sahn", "elusas": "eh loo sahs", "elusate": "eh loo sah teh", "eluse": "eh loo seh",
    "eluthen": "eh loo thayn", "emautou": "eh mau too", "emeina": "eh may nah", "emoi": "eh moy", "emou": "eh moo",
    "ephugen": "eh foo ghen", "episteusa": "eh pees tew sah", "erchomai": "er ko my", "erchomenon": "er ko meh non",
    "erchomenos": "er ko meh noss", "ergon": "er gon", "esomai": "eh so my", "Esomai": "eh so my",
    "esplagchnisthe": "es plahnk nees thay", "estai": "es tie", "estin": "es teen", "Estin": "es teen",
    "etheka": "eh thay kah", "genoito": "gheh noy toh", "ginetai": "ghee neh tie", "ginomai": "ghee no my",
    "ginosko": "ghee nohs koh", "glossa": "glohs sah", "glossan": "glohs sahn", "glosse": "glohs say",
    "glosses": "glohs says", "gnon": "gnon", "gnous": "gnoos", "gnousa": "gnoo sah", "gos": "goss",
    "graphe": "grah fay", "grapho": "grah foh", "graphon": "grah fohn", "graphousa": "grah foo sah",
    "grapso": "grahp soh", "hagios": "hah ghee oss", "hapax": "hah pahx", "heautois": "heh ow toys",
    "heauton": "heh ow tohn", "heautou": "heh ow too", "heautous": "heh ow toos", "hemera": "hay meh rah",
    "hemeran": "hay meh rahn", "hemeras": "hay meh rahs", "hina": "hee nah", "Hina": "hee nah", "hoi": "hoy",
    "hon": "hawn", "hopos": "ho pohs", "hos": "hoss", "hoste": "hohs teh", "hotan": "ho tahn", "hoti": "ho tee",
    "houtos": "hoo toss", "hudor": "hoo dohr", "huios": "hwee oss", "humin": "hoo meen", "hupo": "hoo po",
    "hypo": "hoo po", "Iesou": "ee ay soo", "Ioannes": "ee oh ahn nays", "kaiper": "kye per", "kalos": "kah loss",
    "kata": "kah tah", "kataballo": "kah tah bahl loh", "katakrima": "kah tah kree mah",
    "kateuthunai": "kah tew thoo nye", "Koine": "koy nay", "koine": "koy nay", "kosmos": "kos moss",
    "krino": "kree noh", "kurio": "koo ree oh", "lab": "lahb", "labon": "lah bohn", "labousa": "lah boo sah",
    "lailapos": "lie lah poss", "lailaps": "lie lahps", "lalesei": "lah lay say", "laleso": "lah lay soh",
    "lalounton": "lah loon tohn", "lalountos": "lah loon toss", "lambano": "lahm bah noh",
    "legomenon": "leh go meh non", "legon": "leh gohn", "leipo": "lay poh", "leluka": "leh loo kah",
    "lelukos": "leh loo kohs", "logon": "lo gon", "lu": "loo", "lue": "loo eh", "lueai": "loo eh eye",
    "luei": "loo ay", "lueis": "loo ays", "luesai": "loo eh sigh", "luesthe": "loo es theh", "luetai": "loo eh tie",
    "luete": "loo eh teh", "lueto": "loo eh toh", "luon": "loo ohn", "luetosan": "loo eh toh sahn", "luo": "loo oh",
    "luomai": "loo o my", "luomen": "loo o men", "luometha": "loo o meh thah", "luontai": "loo on tie",
    "luontos": "loo on toss", "luousa": "loo oo sah", "luousi": "loo oo see", "luousin": "loo oo seen",
    "lus": "loos", "lusan": "loo sahn", "lusantos": "loo sahn toss", "lusas": "loo sahs", "lusasa": "loo sah sah",
    "lusate": "loo sah teh", "lusei": "loo say", "luseis": "loo says", "lusete": "loo seh teh", "luso": "loo soh",
    "lusomen": "loo so men", "luson": "loo sawn", "lusousi": "loo soo see", "luthes": "loo thays",
    "luthesomai": "loo thay so my", "martureo": "mahr too reh oh", "marturia": "mahr too ree ah",
    "meinate": "may nah teh", "meine": "may nay", "meinete": "may nay teh", "mene": "meh nay",
    "meneso": "meh neh soh", "menete": "meh nay teh", "meno": "meh noh", "menon": "meh nohn",
    "menoumen": "meh noo men", "merimnon": "meh reem nohn", "meta": "meh tah", "moi": "moy", "nika": "nee kah",
    "nomos": "no moss", "oi": "oy", "os": "oss", "ou": "oo", "ouden": "oo den", "oun": "oon", "ous": "oos",
    "pais": "pice", "panta": "pahn tah", "para": "pah rah", "pas": "pahs", "pasa": "pah sah", "patros": "pah tross",
    "peiso": "pay soh", "peitho": "pay thoh", "peri": "peh ree", "phobeomai": "fo beh o my",
    "phobethete": "fo bay thay teh", "phobou": "fo boo", "phonen": "foh nayn", "phones": "foh nays",
    "phrear": "freh ahr", "pisteu": "pees tew", "pisteuo": "pees tew oh", "pisteuon": "pees tew ohn",
    "pisteus": "pees tews", "pisteusei": "pees tew say", "pneumati": "pnew mah tee", "podos": "po doss",
    "poiei": "poy ay", "poieis": "poy ays", "poieite": "poy ay teh", "poieo": "poy eh oh", "poimen": "poy mayn",
    "poio": "poy oh", "poioumen": "poy oo men", "poiousi": "poy oo see", "polle": "pol lay", "pollon": "pol lohn",
    "pollou": "pol loo", "polu": "po loo", "polun": "po loon", "polus": "po loos",
    "poreuthentes": "po rew then tess", "pous": "poos", "pros": "pross", "proskuneo": "pros koo neh oh",
    "rhemata": "ray mah tah", "sarkos": "sahr koss", "sarx": "sahrx", "seautou": "seh ow too", "soi": "soy",
    "sothe": "soh thay", "sou": "soo", "su": "soo", "tauta": "tau tah", "tes": "tays", "thaumases": "thau mah says",
    "theon": "theh on", "theos": "theh oss", "theou": "theh oo", "tima": "tee mah", "timao": "tee mah oh",
    "timas": "tee mahs", "timate": "tee mah teh", "timeso": "tee may soh", "timo": "tee moh",
    "timomen": "tee moh men", "timosi": "tee moh see", "tithemi": "tee thay mee", "tois": "toys", "tou": "too",
    "touto": "too toh", "trecho": "treh koh", "trechon": "treh kohn", "zon": "zohn",
    # added 2026-12-30 for the rewritten modules 1 to 4
    "heis": "hays", "logou": "lo goo", "thronos": "thro noss", "Ptolemaios": "pto leh my oss",
    "kurios": "koo ree oss", "kurie": "koo ree eh", "apostolos": "ah pos to loss", "dikaios": "dee kye oss",
    "angelon": "ahng gheh lon", "legei": "leh gay", "anthropois": "ahn throh poys",
    "anthropous": "ahn throh poos", "anthrope": "ahn throh peh", "blepei": "bleh pay", "ta": "tah",
    "hai": "hye", "tas": "tahs", "tais": "tice", "tous": "toos", "hodos": "ho doss", "Iesous": "ee ay soos",
    "agnosto": "ahg nohs toh", "theo": "theh oh", "dorou": "doh roo", "doro": "doh roh", "dorois": "doh roys",
    "aletheias": "ah lay thay ahs", "aletheian": "ah lay thay ahn", "glossai": "glohs sye",
    "glosson": "glohs sohn", "glossais": "glohs sice", "glossas": "glohs sahs", "heterais": "heh teh rice",
    "graphes": "grah fays", "graphen": "grah fayn", "kardia": "kar dee ah", "kardias": "kar dee ahs",
    "doxa": "dok sah", "doxes": "dok says", "prophetes": "pro fay tays", "graphei": "grah fay",
    "grapheis": "grah fays", "graphomen": "grah fo men", "graphete": "grah feh teh",
    "graphousi": "grah foo see", "graphousin": "grah foo seen", "ekballei": "ek bahl lay",
    "pisteuomen": "pees tew o men", "pisteuousi": "pees tew oo see", "pisteuousin": "pees tew oo seen",
    "poieei": "poy eh ay", "poie": "poy eh", "abharat": "ah bah raht", "bhar": "bar", "ephere": "eh feh reh",
    "pher": "fer", "akouo": "ah koo oh", "akou": "ah koo", "ekou": "ay koo", "ekouon": "ay koo on",
    "exe": "ek seh", "elege": "eh leh gheh", "elegen": "eh leh ghen", "eleg": "eh leg",
    "edidasken": "eh dee dahs ken", "edidaskes": "eh dee dahs kess", "ekaloun": "eh kah loon",
    "kaleo": "kah leh oh", "elues": "eh loo ess", "elue": "eh loo eh", "eluen": "eh loo en",
    "eluomen": "eh loo o men", "eluete": "eh loo eh teh", "epoiei": "eh poy ay", "epoioun": "eh poy oon",
    "egraphon": "eh grah fon", "egraph": "eh grahf", "didos": "dee dohs", "didosi": "dee doh see",
    "tha": "thah", "grapsousi": "grahp soo see", "grapsousin": "grahp soo seen", "graps": "grahps",
    "grapsomen": "grahp so men", "poieso": "poy ay soh", "agapeso": "ah gah pay soh",
    "agapeseis": "ah gah pay says", "diok": "dee ohk", "diox": "dee ohks", "dioxei": "dee ohk say",
    "dioxousin": "dee ohk soo seen", "lusousin": "loo soo seen", "edakrusen": "eh dah kroo sen",
    "elusen": "eh loo sen", "egrapsa": "eh grahp sah", "egraps": "eh grahps",
    "egrapsamen": "eh grahp sah men", "edioxa": "eh dee ohk sah", "epeisa": "eh pay sah",
    "epoiesa": "eh poy ay sah", "egapesa": "ay gah pay sah", "hemarton": "hay mar ton",
    "hamartano": "hah mar tah noh", "hamart": "hah mart", "hamartan": "hah mar tahn", "elabon": "eh lah bon",
    "elambanon": "eh lahm bah non", "elipes": "eh lee pess", "elipe": "eh lee peh", "elipen": "eh lee pen",
    "elipomen": "eh lee po men", "elipete": "eh lee peh teh", "eleipon": "eh lay pon",
    "eleipes": "eh lay pess", "eleipe": "eh lay peh", "leip": "layp", "eipon": "ay pon", "eidon": "ay don",
    "horao": "ho rah oh", "krinei": "kree nay", "krineis": "kree nays", "krinoumen": "kree noo men",
    "krineite": "kree nay teh", "krinomen": "kree no men", "krinete": "kree neh teh",
    "krinousi": "kree noo see", "menei": "meh nay", "meneis": "meh nays", "meneite": "meh nay teh",
    "menousi": "meh noo see", "emeinas": "eh may nahs", "emeine": "eh may neh", "emeinamen": "eh may nah men",
    "emeinate": "eh may nah teh", "emeinan": "eh may nahn", "emenon": "eh meh non",
    "apostello": "ah pos tel loh", "stello": "stel loh", "stel": "stel", "steil": "stayl",
    "apostelo": "ah pos teh loh", "apesteila": "ah pes tay lah", "apesteilan": "ah pes tay lahn",
    "balo": "bah loh", "eballon": "eh bahl lon", "ebalen": "eh bah len", "polla": "pol lah",
    "lepta": "lep tah", "lelukas": "leh loo kahs", "leluke": "leh loo keh", "leluken": "leh loo ken",
    "lelukamen": "leh loo kah men", "lelukate": "leh loo kah teh", "lelukasi": "leh loo kah see",
    "lelukasin": "leh loo kah seen", "gegrapha": "gheh grah fah", "gegraptai": "gheh grahp tie",
    "pepisteuka": "peh pees tew kah", "episteuon": "eh pees tew on", "anthrop": "ahn throhp",
    # added 2026-12-30 for the rewritten modules 5 to 8 (third declension, pronouns, middle and
    # passive, participles)
    "pod": "pod", "podi": "po dee", "poda": "po dah", "podes": "po dess", "podon": "po dohn", "posi": "po see",
    "podas": "po dahs", "aion": "eye ohn", "aionos": "eye oh noss", "aiona": "eye oh nah", "aionion": "eye oh nee on", "sark": "sahrk",
    "sarxi": "sahrk see", "sarxos": "sahrk soss", "lailap": "lie lahp", "lailapsi": "lie lahp see", "elpid": "el peed", "elpisi": "el pee see",
    "ouk": "ook", "soma": "soh mah", "somat": "soh maht", "somata": "soh mah tah", "somatos": "soh mah toss", "somasi": "soh mah see",
    "pneumatos": "pnew mah toss", "charis": "kah rees", "charit": "kah reet", "charitos": "kah ree toss", "agathou": "ah gah thoo", "agathes": "ah gah thays",
    "agathen": "ah gah thayn", "agathai": "ah gah thigh", "agathais": "ah gah thice", "agathas": "ah gah thahs", "hagia": "hah ghee ah", "hagias": "hah ghee ahs",
    "hagian": "hah ghee ahn", "hagion": "hah ghee on", "oros": "o ross", "demetrios": "day may tree oss", "dikaia": "dee kye ah", "dikaion": "dee kye on",
    "zoen": "zoh ayn", "hodou": "ho doo", "megas": "meh gahs", "megan": "meh gahn", "mega": "meh gah", "megal": "meh gahl",
    "megale": "meh gah lay", "megales": "meh gah lays", "megala": "meh gah lah", "megaloi": "meh gah loy", "megalon": "meh gah lohn", "megalou": "meh gah loo",
    "poll": "pol", "polloi": "pol loy", "pant": "pahnt", "pantos": "pahn toss", "panti": "pahn tee", "pantes": "pahn tess",
    "panton": "pahn tohn", "pantas": "pahn tahs", "pasi": "pah see", "pases": "pah says", "pase": "pah say", "pasan": "pah sahn",
    "pasai": "pah sye", "pason": "pah sohn", "pasais": "pah sice", "pasas": "pah sahs", "ethne": "eth nay", "ethnos": "eth noss",
    "hemeis": "hay mays", "hemon": "hay mohn", "hemin": "hay meen", "hemas": "hay mahs", "humeis": "hoo mays", "humon": "hoo mohn",
    "humas": "hoo mahs", "aute": "ow tay", "autes": "ow tays", "autoi": "ow toy", "autois": "ow toys", "auten": "ow tayn",
    "auto": "ow toh", "pater": "pah ter", "houtoi": "hoo toy", "haute": "how tay", "hautai": "how tie", "toutou": "too too",
    "touton": "too tohn", "tautes": "tow tays", "ekeine": "eh kay nay", "ekeino": "eh kay noh", "ekeinou": "eh kay noo", "ekeinon": "eh kay non",
    "hamartolos": "hah mahr toh loss", "sabbaton": "sahb bah ton", "modion": "mo dee on", "diabolou": "dee ah bo loo", "ginoskeis": "ghee nohs kays", "anaginoskeis": "ah nah ghee nohs kays",
    "esthio": "es thee oh", "katesthio": "kah tes thee oh", "exerchomai": "ek ser ko my", "sullambano": "sool lahm bah noh", "sunelaben": "soo neh lah ben", "laben": "lah ben",
    "exebalen": "ek seh bah len", "bal": "bahl", "seauton": "seh ow ton", "heautes": "heh ow tays", "allos": "ahl loss", "allous": "ahl loos",
    "esosen": "eh soh sen", "dunatai": "doo nah tie", "sosai": "soh sye", "ekkoptetai": "ek kop teh tie", "balletai": "bahl leh tie", "ballei": "bahl lay",
    "poieitai": "poy ay tie", "energeia": "eh ner ghay ah", "mesotes": "meh so tays", "pathos": "pah thoss", "apollumetha": "ah pol loo meh thah", "apollumi": "ah pol loo mee",
    "kataskeuazetai": "kah tahs kew ah zeh tie", "oikos": "oy koss", "tinos": "tee noss", "tis": "tees", "niptontai": "neep ton tie", "cheiras": "kay rahs",
    "hode": "hoh deh", "kathos": "kah thohs", "eipen": "ay pen", "egerthe": "ay gher thay", "egeiro": "eh ghay roh", "eger": "eh gher",
    "eluthes": "eh loo thays", "eluthe": "eh loo thay", "eluthemen": "eh loo thay men", "eluthete": "eh loo thay teh", "eluthesan": "eh loo thay sahn", "luthese": "loo thay say",
    "luthesetai": "loo thay seh tie", "luthesometha": "loo thay so meh thah", "luthesesthe": "loo thay ses theh", "luthesontai": "loo thay son tie", "pempo": "pem poh", "epemphthen": "eh pemf thayn",
    "echthen": "ayk thayn", "ebaptisthen": "eh bahp tees thayn", "egraphe": "eh grah fay", "parakaleo": "pah rah kah leh oh", "paraklethesontai": "pah rah klay thay son tie", "kle": "klay",
    "elthen": "ayl then", "ebaptisthe": "eh bahp tees thay", "ioannou": "ee oh ahn noo", "poreuomai": "po rew o my", "eleusomai": "eh lew so my", "ephobethen": "eh fo bay thayn",
    "gnosomai": "gnoh so my", "lempsomai": "laymp so my", "esometha": "eh so meh thah", "esesthe": "eh ses theh", "esontai": "eh son tie", "ese": "eh say",
    "apekrithe": "ah peh kree thay", "kri": "kree", "gnosesthe": "gnoh ses theh", "tote": "to teh", "epignosomai": "eh pee gnoh so my", "epegnosthen": "eh peh gnohs thayn",
    "elueto": "eh loo eh toh", "eluonto": "eh loo on toh", "elusato": "eh loo sah toh", "metha": "meh thah", "sthe": "stheh", "paraginomai": "pah rah ghee no my",
    "pareginonto": "pah reh ghee non toh", "ebaptizonto": "eh bahp tee zon toh", "ephobethesan": "eh fo bay thay sahn", "phobon": "fo bon", "zao": "zah oh", "luont": "loo ont",
    "luouses": "loo oo says", "peripateo": "peh ree pah teh oh", "peripaton": "peh ree pah tohn", "ballont": "bahl lont", "ballontas": "bahl lon tahs", "eiden": "ay den",
    "adelphous": "ah del foos", "onoma": "o no mah", "epitelesas": "eh pee teh leh sahs", "apeleusomai": "ah peh lew so my", "lusant": "loo sahnt", "lusasi": "loo sah see",
    "labontos": "lah bon toss", "lambanon": "lahm bah nohn", "proselthon": "pro sel thohn", "egeiren": "ay ghay ren", "elth": "elth", "krateo": "krah teh oh",
    "kratesas": "krah tay sahs", "cheiros": "kay ross", "apokritheis": "ah po kree thays", "idontes": "ee don tess", "astera": "ahs teh rah", "echaresan": "eh kah ray sahn",
    "laleo": "lah leh oh", "lalount": "lah loont", "episteusan": "eh pees tew sahn", "ekluomenoi": "eh kloo o meh noy", "baptizontos": "bahp tee zon toss", "baptistou": "bahp tees too",
    "baptistes": "bahp tees tays", "artos": "ahr toss", "akouon": "ah koo ohn", "pempsanti": "pemp sahn tee", "pempsas": "pemp sahs", "nikao": "nee kah oh",
    "nikon": "nee kohn", "adikethe": "ah dee kay thay", "zogreo": "zoh greh oh", "zogron": "zoh grohn", "periphrasis": "peh ree frah sees", "didaskon": "dee dahs kohn",
    "echon": "eh kohn", "exousian": "ek soo see ahn", "gegrammenon": "gheh grahm meh non", "ego": "eh goh", "nto": "n toh",
    # added 2026-12-30 for the rewritten modules 9 to 12 (moods, relative clauses, infinitives,
    # conditions, reading John and the tools of study)
    "akoloutheo": "ah ko loo theh oh", "apelthein": "ah pel thayn", "apoletai": "ah po lay tie",
    "apolontai": "ah po lohn tie", "archelaos": "ahr keh lah oss", "aster": "ahs tayr",
    "basileuei": "bah see lew ay", "chairein": "kye rayn", "christon": "krees ton",
    "christou": "krees too", "dikaioutai": "dee kye oo tie", "echete": "eh keh teh",
    "ekolouthesan": "ay ko loo thay sahn", "enenken": "ay neng ken", "erchetai": "er keh tie",
    "esaia": "ay sah ee ah", "etheasametha": "eh theh ah sah meh thah",
    "genetheto": "gheh nay thay toh", "gennethe": "ghen nay thay", "heoraka": "heh oh rah kah",
    "heos": "heh ohs", "hosa": "ho sah", "hote": "ho teh", "hous": "hoos", "iakob": "ee ah kob",
    "iakobos": "ee ah koh boss", "iesoun": "ee ay soon", "ioudaias": "ee oo dye ahs",
    "ioudaios": "ee oo dye oss", "isaak": "ee sah ahk", "kago": "kah goh",
    "katabantos": "kah tah bahn toss", "klaudios": "klow dee oss", "lusias": "loo see ahs",
    "marias": "mah ree ahs", "marturese": "mahr too ray say", "marturion": "mahr too ree on",
    "martus": "mahr toos", "memartureka": "meh mahr too reh kah", "monogenes": "mo no gheh nays",
    "nomisete": "no mee say teh", "osin": "oh seen", "pein": "payn",
    "pepisteuken": "peh pees tew ken", "pepoiekotos": "peh poy ay ko toss", "phagein": "fah ghayn",
    "phagosin": "fah goh seen", "pheliki": "fay lee kee", "pilatou": "pee lah too",
    "pisteos": "pees teh ohs", "pontiou": "pon tee oo", "pos": "pohs",
    "samareitidos": "sah mah ray tee doss", "samarias": "sah mah ree ahs",
    "stoichomen": "stoy koh men", "tarassestho": "tah rahs ses thoh", "adelphos": "ah del foss",
    "airei": "eye ray", "aiteis": "eye tays", "akekoamen": "ah kay ko ah men",
    "alethine": "ah lay thee nay", "ampelos": "ahm peh loss", "antleo": "ahn tleh oh",
    "antlesai": "ahn tlay sye", "apestalmenos": "ah pes tahl meh noss",
    "apethanen": "ah peh thah nen", "apoleian": "ah poh lay ahn",
    "apollumenois": "ah pol loo meh noys", "apostelle": "ah poss tel lay",
    "apostellei": "ah poss tel lay", "auta": "ow tah", "ballousin": "bahl loo seen",
    "basileian": "bah see lay ahn", "blepeis": "bleh pays", "chairo": "kye roh",
    "charin": "kah reen", "dialektos": "dee ah lek toss", "didaskalian": "dee dahs kah lee ahn",
    "dikaioo": "dee kye o oh", "dikaiosunen": "dee kye o soo nayn",
    "dikaiousthai": "dee kye oos thigh", "dodeka": "doh deh kah", "doulos": "doo loss",
    "doxan": "dok sahn", "dunaimen": "doo nye mayn", "eblethe": "eh blay thay",
    "echomen": "eh ko men", "egennesen": "eh ghen nay sen", "eidotes": "ay do tess",
    "einai": "ay nye", "eirene": "ay ray nay", "ekei": "eh kay", "ekousamen": "ay koo sah men",
    "elthonton": "el thon tohn", "eme": "eh may", "emprosthen": "em pross then",
    "ephagon": "eh fah gon", "ephobethe": "eh fo bay thay", "episteusamen": "eh pees tew sah men",
    "epoiesen": "eh poy ay sen", "erxato": "ayr ksah toh", "exeranthe": "ek say rahn thay",
    "exo": "ek soh", "gennao": "ghen nah oh", "genos": "gheh noss", "gignomai": "ghee gno my",
    "gunaikos": "goo nye koss", "gune": "goo nay", "haptomai": "hahp to my", "haptou": "hahp too",
    "hegemoneuontos": "hay gheh mo new on toss", "hegemoni": "hay gheh mo nee",
    "heorakamen": "heh oh rah kah men", "hes": "hays", "himation": "hee mah tee on", "hois": "hoys",
    "homologeo": "ho mo lo gheh oh", "homologomen": "ho mo lo goh men",
    "homologoumen": "ho mo lo goo men", "huion": "hwee on", "huiou": "hwee oo", "idein": "ee dayn",
    "idou": "ee doo", "kaietai": "kye eh tie", "katabaino": "kah tah bye noh",
    "kataluo": "kah tah loo oh", "katalusai": "kah tah loo sye", "kekritai": "keh kree tie",
    "klema": "klay mah", "klemata": "klay mah tah", "koimethentas": "koy may then tahs",
    "kosmeo": "koss meh oh", "kosmon": "koss mon", "kratisto": "krah tees toh",
    "kurieusei": "koo ree ew say", "kuriou": "koo ree oo", "labe": "lah bay", "labein": "lah bayn",
    "labete": "lah beh teh", "labo": "lah boh", "lege": "leh ghay", "legomen": "leh go men",
    "legontos": "leh gon toss", "legousin": "leh goo seen", "logizometha": "lo ghee zo meh thah",
    "luein": "loo ayn", "lues": "loo ays", "luesthai": "loo es thigh", "luestho": "loo es thoh",
    "luesthosan": "loo es thoh sahn", "luoi": "loo oy", "luosi": "loo oh see", "luou": "loo oo",
    "lusai": "loo sye", "lusato": "loo sah toh", "lusatosan": "loo sah toh sahn", "luse": "loo say",
    "luses": "loo says", "lusosi": "loo soh see", "luthenai": "loo thay nye",
    "marturian": "mahr too ree ahn", "meizon": "may zohn", "mello": "mel loh", "meti": "may tee",
    "metros": "may tross", "mnesteutheises": "mnays tew thay says", "monogene": "mo no gheh nay",
    "monogenous": "mo no gheh noos", "naon": "nah on", "nomisate": "no mee sah teh",
    "nomizo": "no mee zoh", "nomon": "no mon", "nomou": "no moo", "ochloi": "o kloy",
    "ochlon": "o klon", "ophelimos": "oh feh lee moss", "orous": "o roos", "ouses": "oo says",
    "paschoite": "pahs koy teh", "phero": "feh roh", "phthasomen": "fthah soh men",
    "phulais": "foo lice", "piein": "pee ayn", "pino": "pee noh", "pistei": "pees tay",
    "pisteue": "pees tew eh", "pisteuete": "pees tew eh teh", "pisteusosin": "pees tew soh seen",
    "pistin": "pees teen", "pistos": "pees toss", "pneo": "pneh oh", "poiesate": "poy ay sah teh",
    "poiosin": "poy oh seen", "prophete": "pro fay tay", "pur": "poor", "semeia": "say may ah",
    "sozomenois": "soh zo meh noys", "stoicheo": "stoy keh oh", "stoichoumen": "stoy koo men",
    "sunagousin": "soo nah goo seen", "suneterei": "soo neh tay ray", "suntereo": "soon tay reh oh",
    "tarasso": "tah rahs soh", "thalassa": "thah lahs sah", "thalatta": "thah laht tah",
    "theaomai": "theh ah o my", "thelema": "theh lay mah", "thelete": "theh lay teh",
    "thelo": "theh loh", "theopneustos": "theh o pnews toss", "tosauta": "to sow tah",
    "xeraino": "kseh rye noh", "zomen": "zoh men", "photos": "foh toss", "zen": "zayn",
    "phag": "fahg", "nomis": "no mees", "menos": "meh noss", "stal": "stahl", "ble": "bleh", "mein": "mayn",
    "thea": "theh ah", "omai": "o my", "ete": "eh teh",
}
# A sentence can open with a Greek form, so each lowercase key also matches capitalized (Graphei, Tou).
KOINE_GREEK_WORDS.update({k[0].upper() + k[1:]: v for k, v in list(KOINE_GREEK_WORDS.items())
                          if k[0].islower() and k[0].upper() + k[1:] not in KOINE_GREEK_WORDS})
# Biblical Hebrew: modern Israeli values, as module m01 and m02 teach them (a "ah", e "eh", i "ee",
# o "oh", u "oo", ch and kh "kh", q "k", waw "v", ts "ts", ay "eye" and ey "ay"). Doubled letters are
# read single, as modern Israeli speakers say them (hashshamayim "hah shah mah yeem"); a final h after
# a vowel is silent. The plain transliteration (docs/VOICE.md) is spelled for the ear already, so the
# entries were generated from it by one rule set (syllables split before a single consonant and
# between two) and read over by hand. BIBLICAL_HEBREW_CONTEXT handles the transliterations that are
# also English words: the letter he ("hay") and the letter sin ("seen") only where the lesson names
# the letter, and am, people. Left as written because the voice already reads them acceptably: aleph,
# bet, resh, tet, mem, torah, elohim, amen, ben, dam, em, el, et, hem, rosh, eden, and the English
# names (Moses, Isaiah, Deborah...). Greek forms quoted in these lessons use the Koine Greek values.
BIBLICAL_HEBREW_CONTEXT = [
    # the letter he: in a list of letter names, after the, a, final, letter, with, sounded, In
    (r"\b(aleph|bet|gimel|dalet|waw|zayin|chet|tet|yod|kaf|lamed|mem|nun|samekh|ayin|pe|tsade|qof|resh|shin|sin|tav),( and)? he\b", r"\1,\2 hay"),
    (r"\b(aleph|bet|gimel|dalet|waw|zayin|chet|tet|yod|kaf|lamed|mem|nun|samekh|ayin|pe|tsade|qof|resh|shin|sin|tav) and he\b", r"\1 and hay"),
    (r"\bhe(?=,? (?:and )?(?:aleph|bet|gimel|dalet|waw|zayin|chet|tet|yod|kaf|lamed|mem|nun|samekh|ayin|pe|tsade|qof|resh|shin|sin|tav)\b)", "hay"),
    (r"\b(the|a|A|this|final|first|second|letter|with|sounded|In) he\b", r"\1 hay"),
    (r"\bonly he(?=\.)", "only hay"),
    (r"\bhe(?= (?:with (?:a )?(?:patach|segol|qamets|chatef|dot|shureq)|without a dot|has a gap|from chet|the h of|in the middle|marks vowels))", "hay"),
    (r"\bHe(?= marks)", "hay"),
    # the letter sin, beside shin or samekh
    (r"\b((?:[Ss]hin|samekh|both)(?:,| and| from)? )sin\b", r"\1seen"),
    (r"\bsin(?=,? (?:an s|and samekh|alike))", "seen"),
    # am, people
    (r"\bam(?=,? (?:people|chakham)\b)", "ahm"),
    # added 2026-12-30 for modules 5 to 8: the suffixes am and an, more uses of the letter he,
    # the Hitpael syllable hit, the preposition be, the pronoun at, and me as a form of min
    (r"\bam and an\b", "ahm and ahn"),
    (r"\b(with|and) am(?=[.,])", r"\1 ahm"),
    (r"\b(with|and) an(?=[.,])", r"\1 ahn"),
    (r"\bam(?= (?:becomes|matches|or m)\b)", "ahm"),
    (r"\bAm(?= or m\b)", "Ahm"),
    (r"\ban(?= (?:or n|the n of)\b)", "ahn"),
    (r"\bqamets then he\b", "qamets then hay"),
    (r"\broot he(?=,)", "root hay"),
    (r"\b(no|its) he\b", r"\1 hay"),
    (r"\bhas he(?= with)", "has hay"),
    (r"\bHe(?= with (?:i|a short o)\b)", "Hay"),
    (r"\b(syllable|prefix) hit\b", r"\1 heet"),
    (r"\bhit(?=,? (?:yit|in the perfect)\b)", "heet"),
    (r"\b([Bb])e(?=, (?:in|plus|here pronounced)\b| or ke\b| and (?:bayit|asher|yerushalayim|hashamayim|devar|im)\b)", r"\1eh"),
    (r"(?<=Le, )be\b", "beh"),
    (r"(?<=preposition )be\b", "beh"),
    (r"(?<=atah, )at\b", "aht"),
    (r"(?<=ei and )at\b", "aht"),
    (r"\bMe(?= is min\b)", "Meh"),
    (r"(?<='s )he(?= in front)", "hay"),
    # added 2026-12-30 for modules 9 to 12: Hebrew words spelled like English ones, caught only
    # where the sentence shows the Hebrew meaning (the particle she, light, stone, son, the vowel u)
    (r"\bshe(?=, joined)", "sheh"),
    (r"(?<=And )she(?=\?)", "sheh"),
    (r"(?<=see )she(?= as\b)", "sheh"),
    (r"(?<=recognize )she(?= and\b)", "sheh"),
    (r"(?<=rau )or(?= gadol)", "ohr"),
    (r"\bsham(?=,? (?:there|arbaim)\b)", "shahm"),
    (r"\beven(?=, stone)", "eh ven"),
    (r"(?<=noun )bar\b", "bahr"),
    (r"(?<=read )bar(?= as son)", "bahr"),
    (r"(?<=sense of )bar\b", "bahr"),
    (r"\bbar(?= can be Aramaic)", "bahr"),
    (r"(?<=nashqu )var\b", "vahr"),
    (r"(?<=as )var(?= after)", "vahr"),
    (r"(?<=of )yam(?=,)", "yahm"),
    (r"(?<=or )u(?= before)", "oo"),
    (r"(?<=ve or )u(?=,)", "oo"),
    (r"(?<=ending )u\b", "oo"),
    (r"(?<=ending in )u\b", "oo"),
    (r"(?<=begins with )u(?=,)", "oo"),
    (r"\bba(?= bayamim)", "bah"),
    (r"(?<=begin )ba(?=\.)", "bah"),
    (r"\blu(?= (?:hachayitem|and lulei)\b)", "loo"),
]
BIBLICAL_HEBREW_WORDS = {
    # added 2026-12-30 for the rewritten modules 1 to 4 (letters, vowels and syllables, nouns, adjectives)
    "ach": "ahkh", "achi": "ah khee", "ad": "ahd", "agathos": "ah gah thoss", "alpayim": "ahl pah yeem",
    "anashim": "ah nah sheem", "ani": "ah nee", "anokhi": "ah noh khee", "anthropos": "ahn throh poss",
    "aratsot": "ah rah tsoht", "ari": "ah ree", "arim": "ah reem", "arum": "ah room", "av": "ahv",
    "avot": "ah voht", "avraham": "ahv rah hahm", "ayim": "ah yeem", "ayin": "ah yeen", "az": "ahz",
    "banim": "bah neem", "banot": "bah noht", "banu": "bah noo", "bat": "baht", "batim": "bah teem",
    "bayamim": "bah yah meem", "bayit": "bah yeet", "BeGaD": "beh gahd", "begad": "beh gahd",
    "begadkefat": "beh gahd keh faht", "bemidbar": "beh meed bahr", "beno": "beh noh",
    "berit": "beh reet", "bohu": "boh hoo", "boqer": "boh ker", "bukr": "bookr", "cha": "khah",
    "chakham": "khah khahm", "chakhamim": "khah khah meem", "chatef": "khah tef", "chatuf": "khah toof",
    "chesed": "kheh sed", "chet": "khet", "chireq": "khee rek", "chokhmah": "khohkh mah",
    "cholem": "khoh lem", "choshekh": "khoh shekh", "dagesh": "dah ghesh", "dah": "dah",
    "dalet": "dah let", "dalets": "dah lets", "davar": "dah vahr", "derekh": "deh rekh",
    "devarim": "deh vah reem", "devash": "deh vahsh", "dever": "deh ver", "devorah": "deh voh rah",
    "diber": "dee ber", "dol": "dohl", "dvorah": "dvoh rah", "eleh": "eh leh", "emet": "eh met",
    "erets": "eh rets", "gadol": "gah dohl", "ge": "gheh", "gedolim": "gheh doh leem",
    "gimel": "ghee mel", "goy": "goy", "ha": "hah", "haadam": "hah ah dahm", "haarets": "hah ah rets",
    "habbayit": "hah bah yeet", "hachoshekh": "hah khoh shekh", "hadavar": "hah dah vahr",
    "hagadol": "hah gah dohl", "hagedolah": "hah gheh doh lah", "hagoy": "hah goy", "hahar": "hah hahr",
    "hahem": "hah hem", "hahu": "hah hoo", "haish": "hah eesh", "hal": "hahl", "hamaor": "hah mah ohr",
    "hamayim": "hah mah yeem", "hamelekh": "hah meh lekh", "hammelekh": "hah meh lekh", "han": "hahn",
    "haqatan": "hah kah tahn", "har": "hahr", "harasha": "hah rah shah", "harim": "hah reem",
    "harosh": "hah rohsh", "hashamayim": "hah shah mah yeem", "hashanim": "hah shah neem",
    "hashirim": "hah shee reem", "hashomer": "hah shoh mer", "hashshamayim": "hah shah mah yeem",
    "hassus": "hah soos", "hatovah": "hah toh vah", "hatovot": "hah toh voht",
    "hatsadiq": "hah tsah deek", "hayah": "hah yah", "hayamim": "hah yah meem",
    "hayeladim": "hah yeh lah deem", "hayom": "hah yohm", "haytah": "high tah", "hayyom": "hah yohm",
    "hazeh": "hah zeh", "hazot": "hah zoht", "hechakham": "heh khah khahm", "heharim": "heh hah reem",
    "hekhal": "heh khahl", "henah": "heh nah", "hevel": "heh vel", "hi": "hee", "hineh": "hee neh",
    "houtos": "hoo toss", "hu": "hoo", "iesous": "ee ay soos", "im": "eem", "ir": "eer", "ish": "eesh",
    "ishah": "ee shah", "kaf": "kahf", "kafs": "kahfs", "kal": "kahl", "kan": "kahn",
    "kefat": "keh faht", "KePaT": "keh faht", "kesef": "keh sef", "khaved": "khah ved", "khen": "khen",
    "ki": "kee", "kokhav": "koh khahv", "kol": "kohl", "kotevim": "koh teh veem", "kotvim": "koht veem",
    "lah": "lah", "lamed": "lah med", "laylah": "lie lah", "lechem": "leh khem", "lekh": "lekh",
    "lemarbeh": "leh mahr beh", "lim": "leem", "lo": "loh", "lom": "lohm", "mah": "mah",
    "malk": "mahlk", "malkah": "mahl kah", "malkat": "mahl kaht", "malkhut": "mahl khoot",
    "malki": "mahl kee", "mapiq": "mah peek", "masorah": "mah soh rah", "matayim": "mah tah yeem",
    "matoq": "mah tohk", "mayim": "mah yeem", "meari": "meh ah ree", "melakhim": "meh lah kheem",
    "melekh": "meh lekh", "mem": "mem", "meod": "meh ohd", "midbar": "meed bahr",
    "midevash": "mee deh vahsh", "mikh": "meekh", "mikhtav": "meekh tahv", "mikol": "mee kohl",
    "milel": "mee lel", "milra": "meel rah", "mimekha": "mee meh khah", "min": "meen",
    "mipeninim": "mee peh nee neem", "mish": "meesh", "mishkan": "meesh kahn",
    "mizevach": "mee zeh vahkh", "mot": "moht", "naar": "nah ahr", "naqi": "nah kee",
    "nashim": "nah sheem", "nefesh": "neh fesh", "nekhonah": "neh khoh nah", "ninveh": "neen veh",
    "niqud": "nee kood", "noach": "noh ahkh", "nun": "noon", "ot": "oht", "ozen": "oh zen",
    "oznayim": "ohz nah yeem", "panim": "pah neem", "patach": "pah tahkh", "pe": "peh",
    "peninim": "peh nee neem", "qamets": "kah mets", "qibbuts": "kee boots", "qodesh": "koh desh",
    "qof": "kohf", "qudsh": "koodsh", "ra": "rah", "raah": "rah ah", "raglayim": "rahg lah yeem",
    "rah": "rah", "raq": "rahk", "rasha": "rah shah", "regel": "reh ghel", "reshaim": "reh shah eem",
    "reshit": "reh sheet", "roo": "roo", "ruach": "roo ahkh", "sadeh": "sah deh", "samekh": "sah mekh",
    "sefarim": "seh fah reem", "sefer": "seh fer", "segholate": "seh gohl ate",
    "segholates": "seh gohl ates", "segol": "seh gohl", "sha": "shah", "shabat": "shah baht",
    "shabos": "shah bohs", "shalem": "shah lem", "shalom": "shah lohm", "shamayim": "shah mah yeem",
    "shanah": "shah nah", "shanim": "shah neem", "shemoa": "sheh moh ah", "shemot": "sheh moht",
    "shenat": "sheh naht", "shenatayim": "sheh nah tah yeem", "sheva": "sheh vah", "shewa": "sheh vah",
    "shewas": "sheh vahs", "shin": "sheen", "shir": "sheer", "shofekhot": "shoh feh khoht",
    "shofet": "shoh fet", "shofetim": "shoh feh teem", "shureq": "shoo rek", "sifr": "seefr",
    "sifri": "seef ree", "sus": "soos", "susah": "soo sah", "susim": "soo seem", "susot": "soo soht",
    "tav": "tahv", "temimah": "teh mee mah", "tohu": "toh hoo", "torat": "toh raht",
    "torot": "toh roht", "touto": "too toh", "tov": "tohv", "tovah": "toh vah", "tovim": "toh veem",
    "tovot": "toh voht", "tsade": "tsah deh", "tsadiq": "tsah deek", "tsadiqim": "tsah dee keem",
    "tsedaqah": "tseh dah kah", "tsedeq": "tseh dek", "tsere": "tseh reh",
    "udevarim": "oo deh vah reem", "umelekh": "oo meh lekh", "ut": "oot", "uvayit": "oo vah yeet",
    "uven": "oo ven", "va": "vah", "vaani": "vah ah nee", "valaylah": "vah lie lah", "vara": "vah rah",
    "vavohu": "vah voh hoo", "vayhi": "vie hee", "ve": "veh", "vechoshekh": "veh khoh shekh",
    "veemet": "veh eh met", "vehaarets": "veh hah ah rets", "venavon": "veh nah vohn",
    "veyadayim": "veh yah dah yeem", "virushalayim": "vee roo shah lah yeem", "vohu": "voh hoo",
    "waw": "vahv", "ya": "yah", "yaaqov": "yah ah kohv", "yad": "yahd", "yadayim": "yah dah yeem",
    "yamim": "yah meem", "yayin": "yah yeen", "yehoshua": "yeh hoh shoo ah", "yehudah": "yeh hoo dah",
    "yeladim": "yeh lah deem", "yerushalayim": "yeh roo shah lah yeem", "yir": "yeer",
    "yirmeyahu": "yeer meh yah hoo", "yis": "yees", "yisrael": "yees rah el", "yod": "yohd",
    "yom": "yohm", "yomayim": "yoh mah yeem", "zaqen": "zah ken", "zayin": "zah yeen", "zeh": "zeh",
    "zeqenim": "zeh keh neem", "zera": "zeh rah", "zevach": "zeh vahkh", "zot": "zoht",
}
BIBLICAL_HEBREW_WORDS.update({
    # added 2026-12-30 for the rewritten modules 5 to 8 (verbs and stems, pronouns and suffixes,
    # prepositions and construct chains); stem names, short prepositions and suffixes included
    "achad": "ah khahd", "ai": "eye", "al": "ahl", "alai": "ah lie", "alav": "ah lahv",
    "alei": "ah lay", "aleikhem": "ah lay khem", "aleinu": "ah lay noo", "amarti": "ah mahr tee",
    "anachnu": "ah nahkh noo", "asher": "ah sher", "atah": "ah tah", "atem": "ah tem",
    "atenah": "ah teh nah", "atsdiq": "ahts deek", "avikha": "ah vee khah", "avotai": "ah voh tie",
    "ayikh": "ah yeekh", "baasher": "bah ah sher", "bashamayim": "bah shah mah yeem",
    "bayom": "bah yohm", "beit": "bayt", "benei": "beh nay", "berakh": "beh rahkh",
    "beshamayim": "beh shah mah yeem", "bevayit": "beh vah yeet", "beyom": "beh yohm", "bi": "bee",
    "bidvar": "beed vahr", "bimei": "bee may", "binyan": "been yahn", "binyanim": "been yah neem",
    "birushalayim": "bee roo shah lah yeem", "bo": "boh", "borakh": "boh rahkh",
    "chalav": "khah lahv", "chayai": "khah yigh", "chayei": "khah yay", "chayim": "khah yeem",
    "devar": "deh vahr", "devarai": "deh vah rye", "devarav": "deh vah rahv",
    "devarayikh": "deh vah rah yeekh", "devareha": "deh vah reh hah",
    "devareinu": "deh vah ray noo", "devarekha": "deh vah reh khah", "devari": "deh vah ree",
    "devarkha": "deh vahr khah", "devarkhem": "deh vahr khem", "devaro": "deh vah roh",
    "dibber": "dee ber", "divrei": "deev ray", "divreihem": "deev ray hem",
    "divreihen": "deev ray hen", "divreikhem": "deev ray khem", "divreikhen": "deev ray khen",
    "dodi": "doh dee", "edim": "eh deem", "eglah": "eg lah", "eha": "eh hah", "ehyeh": "eh yeh",
    "eihem": "ay hem", "eihen": "ay hen", "eikhem": "ay khem", "eikhen": "ay khen", "ein": "ayn",
    "einu": "ay noo", "eitan": "ay tahn", "ekha": "eh khah", "elai": "eh lie",
    "elav": "eh lahv", "eleha": "eh leh hah", "elekha": "eh leh khah", "eni": "eh nee",
    "enu": "eh noo", "esav": "eh sahv", "eshmerah": "esh meh rah", "eshmor": "esh mohr",
    "eshtammer": "esh tah mer", "etkhem": "et khem", "fe": "feh", "gadal": "gah dahl",
    "gaddel": "gah del", "giddalti": "ghee dahl tee", "giddel": "ghee del",
    "haarets": "hah ah rets", "habeit": "hah bayt", "halakh": "hah lahkh", "hallelu": "hah leh loo",
    "hamalokh": "hah mah lohkh", "hamlekh": "hahm lekh", "hamlikh": "hahm leekh",
    "hanavi": "hah nah vee", "haqol": "hah kohl", "hatovim": "hah toh veem", "hayyuj": "high yooj",
    "hemah": "heh mah", "himlakhta": "heem lahkh tah", "himlakhti": "heem lahkh tee",
    "himlikh": "heem leekh", "hineni": "hee neh nee", "hiphil": "hif eel",
    "hishamer": "hee shah mer", "hishkim": "heesh keem", "hishlikh": "heesh leekh",
    "hishtachavah": "heesh tah khah vah", "hishtammer": "heesh tah mer",
    "hithallekh": "heet hah lekh", "hitpael": "heet pah ell", "hitpallel": "heet pah lel",
    "hitqaddesh": "heet kah desh", "hitsdiq": "heets deek", "homlakh": "hohm lahkh",
    "hophal": "hof ahl", "hoshlakh": "hohsh lahkh", "hoshlakhta": "hohsh lahkh tah",
    "hullal": "hoo lahl", "imanu": "ee mah noo", "imi": "ee mee", "imo": "ee moh",
    "ivri": "eev ree", "jenni": "yen nee", "kaasher": "kah ah sher", "kamokha": "kah moh khah",
    "kamoni": "kah moh nee", "katav": "kah tahv", "ke": "keh", "keachad": "keh ah khahd",
    "kha": "khah", "khaf": "khahf", "khamokha": "khah moh khah", "kihen": "kee hen",
    "kitvu": "keet voo", "kohen": "koh hen", "laarets": "lah ah rets", "lahem": "lah hem",
    "lakhem": "lah khem", "lamad": "lah mahd", "lanu": "lah noo", "le": "leh",
    "ledavid": "leh dah veed", "lefanai": "leh fah nigh", "lefanav": "leh fah nahv",
    "lehavdil": "leh hahv deel", "lekha": "leh khah", "lemalkhei": "leh mahl khay",
    "lemelekh": "leh meh lekh", "leyishai": "leh yee shy", "li": "lee", "lifnei": "leef nay",
    "limmed": "lee med", "lishmor": "leesh mohr", "lummad": "loo mahd", "malakh": "mah lahkh",
    "malkhei": "mahl khay", "malokh": "mah lohkh", "mamlikh": "mahm leekh", "mappiq": "mah peek",
    "maqqef": "mah kef", "mashal": "mah shahl", "mashmia": "mahsh mee ah", "mashol": "mah shohl",
    "mavet": "mah vet", "meavotai": "meh ah voh tie", "megaddel": "meh gah del",
    "megureihem": "meh goo ray hem", "mehullal": "meh hoo lahl", "melummad": "meh loo mahd",
    "melummadah": "meh loo mah dah", "mevorakh": "meh voh rahkh", "mi": "mee",
    "mimeni": "mee meh nee", "mimenu": "mee meh noo", "mishmar": "meesh mahr",
    "mishmeret": "meesh meh ret", "mishpat": "meesh paht", "mistatter": "mees tah ter",
    "mit": "meet", "mithallekh": "meet hah lekh", "mitsvah": "meets vah", "mitsvot": "meets voht",
    "mitsvotai": "meets voh tie", "mizmor": "meez mohr", "mo": "moh", "moshlakh": "mohsh lahkh",
    "mushlakh": "moosh lahkh", "nafshekha": "nahf sheh khah",
    "natenah": "nah teh nah", "navi": "nah vee", "nidberu": "need beh roo", "nikh": "neekh",
    "nikhtav": "neekh tahv", "nilcham": "neel khahm", "niphal": "nif ahl", "nishma": "neesh mah",
    "nishmar": "neesh mahr", "nishmerah": "neesh meh rah", "nishmor": "neesh mohr", "nit": "neet",
    "nitstaddaq": "neets tah dahk", "nu": "noo", "otah": "oh tah", "otam": "oh tahm",
    "otanu": "oh tah noo", "oti": "oh tee", "oto": "oh toh", "piel": "pee ell", "pual": "poo ahl",
    "qadash": "kah dahsh", "qal": "kahl", "qam": "kahm", "qatal": "kah tahl", "qere": "keh ray",
    "qiddesh": "kee desh", "qodshi": "kohd shee", "qol": "kohl", "ramah": "rah mah",
    "rokhev": "roh khev", "rokhvo": "rohkh voh", "romamti": "roh mahm tee", "shafat": "shah faht",
    "shama": "shah mah", "shamar": "shah mahr", "shamarnu": "shah mahr noo",
    "shamart": "shah mahrt", "shamarta": "shah mahr tah", "shamarti": "shah mahr tee",
    "shamerah": "shah meh rah", "shameru": "shah meh roo", "shamor": "shah mohr",
    "shavar": "shah vahr", "shemar": "sheh mahr", "shemarah": "sheh mah rah",
    "shemaram": "sheh mah rahm", "shemarani": "sheh mah rah nee", "shemaranu": "sheh mah rah noo",
    "shemarkha": "sheh mahr khah", "shemaro": "sheh mah roh", "shemartem": "sheh mahr tem",
    "shemarten": "sheh mahr ten", "shemor": "sheh mohr", "shemornah": "sheh mohr nah",
    "shenei": "sheh nay", "shibber": "shee ber", "shimri": "sheem ree", "shimru": "sheem roo",
    "shmor": "shmohr", "shomer": "shoh mer", "shomreni": "shohm reh nee", "shomro": "shohm roh",
    "shubbar": "shoo bahr", "sifrenu": "seef reh noo", "sifro": "seef roh", "susam": "soo sahm",
    "susei": "soo say", "susekh": "soo sekh", "susenu": "soo seh noo", "susi": "soo see",
    "suskha": "soos khah", "suskhem": "soos khem", "suskhen": "soos khen", "suso": "soo soh",
    "ta": "tah", "tachat": "tah khaht", "tamut": "tah moot",
    "ti": "tee", "tignov": "teeg nohv", "timlokh": "teem lohkh", "timshol": "teem shohl",
    "tira": "tee rah", "tishmeri": "teesh meh ree", "tishmeru": "teesh meh roo",
    "tishmor": "teesh mohr", "tishmornah": "teesh mohr nah", "torati": "toh rah tee",
    "torato": "toh rah toh", "tsadaq": "tsah dahk", "tsidqat": "tseed kaht",
    "udevash": "oo deh vahsh", "umibeit": "oo mee bayt", "ushmor": "oosh mohr",
    "uvaasher": "oo vah ah sher", "vaeshtammer": "vah esh tah mer", "vayam": "vah yahm",
    "vayomer": "vah yoh mer", "vehayadayim": "veh hah yah dah yeem", "venishma": "veh neesh mah",
    "verokhvo": "veh rohkh voh", "veromamti": "veh roh mahm tee",
    "veyishmerekha": "veh yeesh meh reh khah", "yaaqov": "yah ah kohv", "yaaseh": "yah ah seh",
    "yadati": "yah dah tee", "yahargeni": "yah hahr gheh nee", "yamai": "yah my",
    "yameinu": "yah may noo", "yamlekh": "yahm lekh", "yamlikh": "yahm leekh", "yare": "yah reh",
    "yedei": "yeh day", "yegaddel": "yeh gah del", "yehi": "yeh hee", "yehullal": "yeh hoo lahl",
    "yein": "yayn", "yelammed": "yeh lah med", "yelummad": "yeh loo mahd", "yemei": "yeh may",
    "yevarekh": "yeh vah rekh", "yigdal": "yeeg dahl", "yihyeh": "yeeh yeh",
    "yilachem": "yee lah khem", "yilmad": "yeel mahd", "yimlokh": "yeem lohkh", "yishai": "yee shy",
    "yishamer": "yee shah mer", "yishmerehu": "yeesh meh reh hoo",
    "yishmereni": "yeesh meh reh nee", "yishmeru": "yeesh meh roo", "yishmor": "yeesh mohr",
    "yishmorkha": "yeesh mohr khah", "yit": "yeet",
    "yitqaddesh": "yeet kah desh", "yomlakh": "yohm lahkh", "yullad": "yoo lahd",
    "zakhar": "zah khahr", "zakharnu": "zah khahr noo", "zakhor": "zah khohr", "zavah": "zah vah",
    "zavat": "zah vaht", "zeqan": "zeh kahn", "ziqnei": "zeek nay",
    "ni": "nee", "aten": "ah ten", "ei": "ay",
})
BIBLICAL_HEBREW_WORDS.update({
    # added 2026-12-30 for the rewritten modules 9 to 12 (narrative verbs, word order, clauses,
    # Genesis 1 and reading tools); ei is said "ay" and ai or ay "eye", as in modules 5 to 8
    "adamah": "ah dah mah", "ahavta": "ah hahv tah", "ala": "ah lah", "aleha": "ah leh hah",
    "alehem": "ah leh hem", "amarta": "ah mahr tah", "arbaim": "ahr bah eem", "asah": "ah sah",
    "aseret": "ah seh ret", "ashchit": "ahsh kheet", "ashrei": "ahsh ray", "avdi": "ahv dee",
    "baah": "bah ah", "baarets": "bah ah rets", "baatsat": "bah ah tsaht",
    "babegadim": "bah beh gah deem", "baboqer": "bah boh ker", "bachoshekh": "bah khoh shekh",
    "bara": "bah rah", "barach": "bah rahkh", "beerets": "beh eh rets", "beni": "beh nee",
    "bereshit": "beh reh sheet", "chamishi": "khah mee shee", "chamishim": "khah mee sheem",
    "chamoro": "khah moh roh", "davaq": "dah vahk", "echad": "eh khahd", "echav": "eh khahv",
    "emtsa": "em tsah", "erev": "eh rev", "etnenah": "et neh nah", "eved": "eh ved",
    "haam": "hah ahm", "haberit": "hah beh reet", "hachayitem": "hah khah yee tem",
    "hadevarim": "hah deh vah reem", "haeleh": "hah eh leh", "haeven": "hah eh ven",
    "haholkhim": "hah hohl kheem", "halaylah": "hah lie lah", "hanaar": "hah nah ahr",
    "hanachash": "hah nah khahsh", "haor": "hah ohr", "haragti": "hah rahg tee",
    "haraqia": "hah rah kee ah", "hasefer": "hah seh fer", "hashalit": "hah shah leet",
    "hashevii": "hah sheh vee ee", "hashishi": "hah shee shee", "hashofetim": "hah shoh feh teem",
    "hashorashim": "hah shoh rah sheem", "hatov": "hah tohv", "hayabashah": "hah yah bah shah",
    "hayu": "hah yoo", "itkha": "eet khah", "itt": "eet", "kaari": "kah ah ree",
    "kautzsch": "kowtch", "kenim": "keh neem", "koehler": "ker ler", "laasot": "lah ah soht",
    "lamayim": "lah mah yeem", "laor": "lah ohr", "laraqia": "lah rah kee ah",
    "layabashah": "lah yah bah shah", "livroach": "leev roh ahkh", "lulei": "loo lay",
    "maasu": "mah ah soo", "mamlakhah": "mahm lah khah", "matsa": "mah tsah", "mavdil": "mahv deel",
    "merachefet": "meh rah kheh fet", "meraglim": "meh rahg leem", "miqveh": "meek veh",
    "mitachat": "mee tah khaht", "muraoka": "moo rah oh kah", "naaseh": "nah ah seh",
    "nachnu": "nahkh noo", "nashaq": "nah shahk", "nashqu": "nahsh koo", "natan": "nah tahn",
    "omed": "oh med", "oniyah": "oh nee yah", "otkha": "oht khah", "oved": "oh ved",
    "penei": "peh nay", "qara": "kah rah", "qum": "koom", "raav": "rah ahv", "raqia": "rah kee ah",
    "rau": "rah oo", "revii": "reh vee ee", "roeh": "roh eh", "shamah": "shah mah",
    "shefot": "sheh foht", "shehayah": "sheh hah yah", "shelishi": "sheh lee shee",
    "sheni": "sheh nee", "sheyihyeh": "sheh yeeh yeh", "shokhev": "shoh khev",
    "takamitsu": "tah kah mee tsoo", "tarshishah": "tahr shee shah", "techillat": "teh khee laht",
    "tehom": "teh hohm", "tiqneh": "teek neh", "tishlach": "teesh lahkh", "tson": "tsohn",
    "ulehavdil": "oo leh hahv deel", "ulemiqveh": "oo leh meek veh", "uvein": "oo vayn",
    "vachamishah": "vah khah mee shah", "vaomar": "vah oh mahr", "vatitba": "vah teet bah",
    "vayaas": "vah yah ahs", "vayachavosh": "vah yah khah vohsh", "vayakh": "vah yahkh",
    "vayaqom": "vah yah kohm", "vayar": "vah yahr", "vayashkem": "vah yahsh kem",
    "vayashq": "vah yahshk", "vayavdel": "vah yahv del", "vayeda": "vah yeh dah",
    "vayeehav": "vah yeh eh hahv", "vayelekh": "vah yeh lekh", "vayered": "vah yeh red",
    "vayikhtov": "vah yeekh tohv", "vayimlokh": "vah yeem lohkh", "vayimtsa": "vah yeem tsah",
    "vayipol": "vah yee pohl", "vayiqach": "vah yee kahkh", "vayiqra": "vah yeek rah",
    "vayiqtol": "vah yeek tohl", "vayishaq": "vah yee shahk", "vayishbot": "vah yeesh boht",
    "vayishlach": "vah yeesh lahkh", "vayishmor": "vah yeesh mohr", "vaykhal": "vie khahl",
    "vaykhasuhu": "vie khah soo hoo", "vayokhelu": "vah yoh kheh loo", "vayqadesh": "vie kah desh",
    "vayqala": "vie kah lah", "vayqanu": "vie kah noo", "vayvarekh": "vie vah rekh",
    "veahavta": "veh ah hahv tah", "veala": "veh ah lah", "veamarta": "veh ah mahr tah",
    "veaviv": "veh ah veev", "vedavaq": "veh dah vahk", "veeinenu": "veh ay neh noo",
    "veet": "veh et", "vehamelekh": "veh hah meh lekh", "vehanachash": "veh hah nah khahsh",
    "vehayu": "veh hah yoo", "vehu": "veh hoo", "velachoshekh": "veh lah khoh shekh",
    "velo": "veh loh", "venasati": "veh nah sah tee", "venoach": "veh noh ahkh",
    "veqatal": "veh kah tahl", "veqayin": "veh kah yeen", "veruach": "veh roo ahkh",
    "veshamar": "veh shah mahr", "veshamarta": "veh shah mahr tah",
    "veshamarti": "veh shah mahr tee", "veshamata": "veh shah mah tah",
    "veshinantam": "veh shee nahn tahm", "veteraeh": "veh teh rah eh", "veyomar": "veh yoh mahr",
    "veyosef": "veh yoh sef", "vihi": "vee hee", "visdom": "vees dohm", "vo": "voh",
    "voqer": "voh ker", "yaazov": "yah ah zohv", "yabashah": "yah bah shah", "yadkha": "yahd khah",
    "yafo": "yah foh", "yaqum": "yah koom", "yarad": "yah rahd", "yashav": "yah shahv",
    "yeshev": "yeh shev", "yicham": "yee khahm", "yikhtov": "yeekh tohv", "yishaq": "yee shahk",
    "yiten": "yee ten", "yo": "yoh", "yomar": "yoh mahr", "yonah": "yoh nah",
})
BIBLICAL_HEBREW_WORDS.update({k[0].upper() + k[1:]: v for k, v in list(BIBLICAL_HEBREW_WORDS.items())
                              if k[0].islower() and k[0].upper() + k[1:] not in BIBLICAL_HEBREW_WORDS})
RESPELL_SUBJECT = {"koine-greek": {2: KOINE_GREEK_CONTEXT + [
    (re.compile(r"\b(?:" + "|".join(sorted(KOINE_GREEK_WORDS, key=len, reverse=True)) + r")\b"),
     lambda m: KOINE_GREEK_WORDS[m.group(0)])]},
                   "biblical-hebrew": {2: BIBLICAL_HEBREW_CONTEXT + [
    (re.compile(r"\b(?:" + "|".join(sorted(BIBLICAL_HEBREW_WORDS, key=len, reverse=True)) + r")\b"),
     lambda m: BIBLICAL_HEBREW_WORDS[m.group(0)])]}}
DIGIT_WORDS = "zero one two three four five six seven eight nine".split()
# Names that take a regnal number. Profile 2 reads a lone V or X as a numeral only after one of
# these or a CARDINAL_BEFORE_ROMAN word, so "Let X be", "Malcolm X" and "Cygnus X" keep their letter.
REGNAL_NAMES = set(
    "Elizabeth Charles James Henry Peter Catherine Napoleon Francis Frederick Louis William Mary Edward George "
    "Richard Philip Alexander Nicholas Leo Gregory Innocent Clement Urban Pius John Paul Darius Xerxes Ferdinand "
    "Isabella Selim Suleiman Mehmed Chandragupta Constantine Justinian Otto Cyrus Artaxerxes Ramesses Benedict "
    "Alfonso Boniface Celestine Sixtus Julius Adrian Martin Stephen Victor Christian Gustav Olaf Harald Ivan "
    "Basil Leopold Maximilian Rudolf Sigismund Wenceslaus Casimir Ptolemy Antiochus Seleucus Mithridates "
    "Thutmose Amenhotep Seti Shapur Khosrow Murad Bayezid Ahmed Mahmud Osman Menelik Tewodros Yohannes".split())


def cardinal(n):
    """470 -> four hundred seventy; 5800 -> five thousand eight hundred; 1250000 -> one million two hundred fifty thousand."""
    if n < 100:
        return two(n) or "zero"
    if n < 1000:
        h, r = divmod(n, 100)
        return ONES[h] + " hundred" + (" " + two(r) if r else "")
    for size, name in ((10 ** 12, "trillion"), (10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= size:
            h, r = divmod(n, size)
            if h >= 1000:   # beyond trillions: read the digits
                return " ".join(DIGIT_WORDS[int(d)] for d in str(n))
            return cardinal(h) + " " + name + (" " + cardinal(r) if r else "")
    return str(n)


def ordinal_words(n):
    """16 -> sixteenth; 761 -> seven hundred sixty-first; 100 -> one hundredth."""
    if n < 100:
        return ordinal(n)
    h, r = divmod(n, 100)
    return cardinal(h * 100) + (" " + ordinal(r) if r else "th")


def spell_numbers(t):
    """Profile 2: every digit left by the profile-1 rules becomes words, so no engine has to guess how
    to read a number (Phonon's own rewriting reads 1054 as "1 thousand 54" and "the Sun." as "the Sunday")."""
    # money: $20 -> twenty dollars; $3.50 -> three dollars and fifty cents; $1.5 million -> one point five million dollars
    def money(m):
        whole, cents, scale = m.group(1).replace(",", ""), m.group(2), m.group(3)
        if scale:
            return f"{whole}{'.' + cents if cents else ''} {scale.strip()} dollars"
        out = f"{whole} dollar" + ("" if whole == "1" else "s")
        return out + (f" and {int(cents)} cent" + ("" if int(cents) == 1 else "s") if cents and len(cents) == 2 else "")
    t = re.sub(r"\$(\d[\d,]*)(?:\.(\d+))?( (?:thousand|million|billion|trillion))?", money, t)
    # ordinals: 16th -> sixteenth, 761st -> seven hundred sixty-first (also mid-20th, 19th-century)
    t = re.sub(r"(?<![\d.,])(\d{1,4})(?:st|nd|rd|th)\b", lambda m: ordinal_words(int(m.group(1))), t)
    # decades the profile-1 rules leave: 370s -> three seventies, 700s -> seven hundreds, 60s -> sixties
    def decade(m):
        n = int(m.group(1))
        if n < 100:
            return plural_decade(two(n))
        h, r = divmod(n, 100)
        return ONES[h] + (" hundreds" if r == 0 else " " + plural_decade(two(r)))
    t = re.sub(r"(?<![\d.,])([1-9]\d?0)s\b", decade, t)
    # years 1010-1099 and 2010-2099: ten fifty-four, twenty twenty-three
    t = re.sub(r"(?<![\d,.])\b(10[1-9]\d|20[1-9]\d)\b(?![,.]?\d)",
               lambda m: two(int(m.group(1)[:2])) + " " + two(int(m.group(1)[2:])), t)
    # letter-digit codes: G3P -> G 3 P, p53 -> p 53, Cas9 -> Cas 9, 1s -> 1 s, COVID-19 -> COVID 19
    t = re.sub(r"(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])", " ", t)
    t = re.sub(r"(?<=[A-Za-z])-(?=\d)|(?<=\d)-(?=[A-Za-z])", " ", t)
    t = re.sub(r"(?<=\d)-(?=\d)", " to ", t)
    # decimals: 4.4 -> four point four; 365.2422 -> three hundred sixty-five point two four two two
    t = re.sub(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)\.(\d+)(?![\w]|\.\d)",
               lambda m: cardinal(int(m.group(1).replace(",", ""))) + " point "
               + " ".join(DIGIT_WORDS[int(d)] for d in m.group(2)), t)
    # whole numbers, with or without thousands commas
    t = re.sub(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?!\w)", lambda m: cardinal(int(m.group(1).replace(",", ""))), t)
    t = re.sub(r"\d", lambda m: " " + DIGIT_WORDS[int(m.group(0))] + " ", t)   # anything still left, digit by digit
    t = re.sub(r",(?=[A-Za-z])", ", ", t)
    return re.sub(r"\s{2,}", " ", t).strip()


# --- Spoken mathematics (profile 2+, depth-expansion lessons) -------------------------------
# Display math in lesson markdown ($...$ inline, $$...$$ display) is typeset on screen by KaTeX
# (web/js/markdown.js); for narration it is verbalised here first: \frac{a}{b} reads "a over b",
# \int_0^1 f(x)\,dx reads "the integral from 0 to 1 of f of x d x". Every construct below is absent
# from the pre-expansion corpus (no $ spans, TeX commands, or non-ASCII math symbols in any lesson),
# so no published recording's normalised text - and therefore no text hash - changes. Profile 1
# never calls this: John's recordings keep their frozen text byte for byte.
_MATH_CMD_WORDS = {
    "alpha": "alpha", "beta": "beta", "gamma": "gamma", "delta": "delta", "epsilon": "epsilon",
    "zeta": "zeta", "eta": "eta", "theta": "theta", "iota": "iota", "kappa": "kappa",
    "lambda": "lambda", "mu": "mu", "nu": "nu", "xi": "xi", "rho": "rho", "sigma": "sigma",
    "tau": "tau", "phi": "phi", "chi": "chi", "psi": "psi", "omega": "omega",
    "Gamma": "capital gamma", "varepsilon": "epsilon", "vartheta": "theta",
    "varphi": "phi", "varrho": "rho", "varsigma": "sigma", "varpi": "pi", "Delta": "capital delta", "Theta": "capital theta",
    "Lambda": "capital lambda", "Xi": "capital xi", "Pi": "capital pi", "Sigma": "capital sigma",
    "Phi": "capital phi", "Psi": "capital psi", "Omega": "capital omega",
    "le": "less than or equal to", "leq": "less than or equal to", "ge": "greater than or equal to",
    "geq": "greater than or equal to", "ne": "not equal to", "neq": "not equal to",
    "approx": "approximately", "infty": "infinity", "in": "in", "notin": "not in",
    "subset": "subset", "subseteq": "subset of", "supset": "superset", "cup": "union",
    "cap": "intersect", "emptyset": "the empty set", "partial": "partial", "nabla": "del",
    "forall": "for all", "exists": "there exists", "Rightarrow": "implies", "to": "to",
    "mapsto": "maps to", "iff": "if and only if", "neg": "not", "equiv": "is equivalent to",
    "wedge": "and", "vee": "or", "land": "and", "lor": "or", "lnot": "not",
    "rightarrow": "to", "leftarrow": "from", "times": "times", "cdot": "times",
    "div": "divided by", "pm": "plus or minus", "mp": "minus or plus", "propto": "proportional to",
    "sim": "is similar to", "cong": "is congruent to", "perp": "perpendicular to",
    "parallel": "parallel to", "angle": "angle", "degree": "degrees",
    "sin": "sine", "cos": "cosine", "tan": "tangent", "sec": "secant", "csc": "cosecant",
    "cot": "cotangent", "sinh": "hyperbolic sine", "cosh": "hyperbolic cosine",
    "log": "log", "ln": "natural log", "exp": "exponential", "lim": "the limit",
    "min": "minimum", "max": "maximum", "sup": "supremum", "inf": "infimum",
    "det": "determinant", "dim": "dimension", "ker": "kernel", "span": "span",
    "gcd": "gcd", "Pr": "probability", "E": "expected value",
}
_MATH_BLACKBOARD = {
    "R": "the real numbers", "Q": "the rational numbers", "Z": "the integers",
    "N": "the natural numbers", "C": "the complex numbers", "P": "probability space",
}
_MATH_UNI = {}
for _ch, _w in [
    ("\u222b", "integral"), ("\u2211", "sum"), ("\u220f", "product"), ("\u221a", "square root of"),
    ("\u221e", "infinity"), ("\u2264", "less than or equal to"), ("\u2265", "greater than or equal to"),
    ("\u2260", "not equal to"), ("\u2248", "approximately"), ("\u2208", "in"), ("\u2209", "not in"),
    ("\u2282", "subset of"), ("\u2286", "subset of"), ("\u222a", "union"), ("\u2229", "intersect"),
    ("\u2205", "the empty set"), ("\u2202", "partial"), ("\u2207", "del"), ("\u2200", "for all"),
    ("\u2203", "there exists"), ("\u21d2", "implies"), ("\u2192", "to"), ("\u2190", "from"),
    ("\u00b7", "times"), ("\u00d7", "times"), ("\u00f7", "divided by"), ("\u00b1", "plus or minus"),
    ("\u2213", "minus or plus"), ("\u221d", "proportional to"), ("\u223c", "is similar to"),
    ("\u03b1", "alpha"), ("\u03b2", "beta"), ("\u03b3", "gamma"), ("\u03b4", "delta"),
    ("\u03b5", "epsilon"), ("\u03b8", "theta"), ("\u03bb", "lambda"), ("\u03bc", "mu"),
    ("\u03c0", "pi"), ("\u03c1", "rho"), ("\u03c3", "sigma"), ("\u03c4", "tau"),
    ("\u03c6", "phi"), ("\u03c8", "psi"), ("\u03c9", "omega"), ("\u0394", "capital delta"),
    ("\u03a9", "capital omega"), ("\u03a3", "capital sigma"), ("\u03a0", "capital pi"),
    ("\u00b2", "squared"), ("\u00b3", "cubed"), ("\u00b9", "to the power 1"),
]:
    _MATH_UNI[_ch] = _w


def _tex_arg(s, i):
    """Parse one TeX argument at s[i]: a braced group or a single token. Returns (content, next_i)."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i < len(s) and s[i] == "{":
        depth, j = 0, i
        while j < len(s):
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
                if depth == 0:
                    return s[i + 1:j], j + 1
            j += 1
        return s[i + 1:], len(s)
    if i < len(s) and s[i] == "\\":
        m = re.match(r"\\[A-Za-z]+", s[i:])
        if m:
            return m.group(0), i + m.end()
    return (s[i] if i < len(s) else ""), min(i + 1, len(s))


def _verbalise_tex(tex):
    """One TeX math span -> spoken words, reading left to right."""
    out, i, n = [], 0, len(tex)
    while i < n:
        ch = tex[i]
        if ch == "\\":
            m = re.match(r"\\([A-Za-z]+)", tex[i:])
            if not m:  # \, \; \{ \} \\ spacing/escapes: say nothing
                i += 2
                continue
            cmd, i = m.group(1), i + m.end()
            if cmd in ("frac", "dfrac", "tfrac"):
                a, i = _tex_arg(tex, i)
                b, i = _tex_arg(tex, i)
                out.append(f"{_verbalise_tex(a)} over {_verbalise_tex(b)}")
            elif cmd == "sqrt":
                if i < n and tex[i] == "[":
                    j = tex.find("]", i)
                    root = _verbalise_tex(tex[i + 1:j]) if j > 0 else ""
                    a, i = _tex_arg(tex, j + 1 if j > 0 else i)
                    out.append(f"the {root} root of {_verbalise_tex(a)}")
                else:
                    a, i = _tex_arg(tex, i)
                    out.append(f"the square root of {_verbalise_tex(a)}")
            elif cmd in ("int", "sum", "prod", "lim"):
                word = {"int": "the integral", "sum": "the sum", "prod": "the product",
                        "lim": "the limit"}[cmd]
                lo = hi = None
                for _ in range(2):
                    if i < n and tex[i] == "_":
                        arg, i = _tex_arg(tex, i + 1)
                        lo = _verbalise_tex(arg)
                    elif i < n and tex[i] == "^":
                        arg, i = _tex_arg(tex, i + 1)
                        hi = _verbalise_tex(arg)
                    else:
                        break
                seg = word
                if cmd == "lim":
                    if lo:
                        seg += " as " + re.sub(r"\bto\b", "approaches", lo, count=1)
                else:
                    if lo:
                        seg += " from " + lo
                    if hi:
                        seg += " to " + hi
                out.append(seg)
            elif cmd == "mathbb":
                a, i = _tex_arg(tex, i)
                out.append(_MATH_BLACKBOARD.get(a.strip(), _verbalise_tex(a)))
            elif cmd in ("mathbf", "mathrm", "mathit", "mathcal", "mathscr", "mathfrak", "text", "operatorname"):
                a, i = _tex_arg(tex, i)
                # Plain words inside \text{...} stay whole words; letter-by-letter spacing
                # would make the voice spell them out.
                word = a if re.fullmatch(r"[A-Za-z ]+", a) else _verbalise_tex(a)
                if cmd == "operatorname" and i < n and tex[i] == "(":
                    j = tex.find(")", i)
                    if j > 0:  # Gal(E/F) -> "Gal of E over F", never "Gal times ..."
                        word = f"{word} of {_verbalise_tex(tex[i + 1:j])}"
                        i = j + 1
                out.append(word)
            elif cmd in ("overline", "bar"):
                a, i = _tex_arg(tex, i)
                out.append(f"{_verbalise_tex(a)} bar")
            elif cmd == "hat":
                a, i = _tex_arg(tex, i)
                out.append(f"{_verbalise_tex(a)} hat")
            elif cmd == "tilde":
                a, i = _tex_arg(tex, i)
                out.append(f"{_verbalise_tex(a)} tilde")
            elif cmd == "vec":
                a, i = _tex_arg(tex, i)
                out.append(f"vector {_verbalise_tex(a)}")
            elif cmd in ("left", "right", "big", "Big", "bigg", "Bigg"):
                _a, i = _tex_arg(tex, i)  # bracket size word: drop it, keep following text
            elif cmd in _MATH_CMD_WORDS:
                word = _MATH_CMD_WORDS[cmd]
                if cmd in ("det", "dim", "ker", "gcd", "Pr") and i < n and tex[i] == "(":
                    j = tex.find(")", i)
                    if j > 0:  # det(A) -> "determinant of A", never "determinant times A"
                        word = f"{word} of {_verbalise_tex(tex[i + 1:j])}"
                        i = j + 1
                out.append(word)
            else:
                out.append(cmd)  # unknown command: the bare word is read acceptably
            continue
        if ch in "^_":
            arg, i = _tex_arg(tex, i + 1)
            v = _verbalise_tex(arg)
            if ch == "^":
                out.append(" squared" if v == "2" else " cubed" if v == "3" else f" to the power {v}")
            else:
                out.append(f" sub {v}")
            continue
        if ch == "{" or ch == "}":
            i += 1
            continue
        if ch in _MATH_UNI:
            out.append(_MATH_UNI[ch])
            i += 1
            continue
        if ch == "<":
            out.append(" less than ")
            i += 1
            continue
        if ch == ">":
            out.append(" greater than ")
            i += 1
            continue
        if ch == "|":  # absolute-value bars: prose around the span carries the meaning
            i += 1
            continue
        if ch == "-":
            out.append("minus")
            i += 1
            continue
        out.append(ch)
        i += 1
    # Join with spaces: consecutive verbalised pieces (\cos then \theta, d then \nu) must not
    # glue into one unreadable token. Punctuationspacing is repaired below and in the base rules.
    s = " ".join(out)
    s = re.sub(r"(\d)\s*\.\s*(\d)", r"\1.\2", s)
    s = re.sub(r"(\d)\s*,\s*(\d)", r"\1, \2", s)
    # Function application speaks as "f of x"; other parentheses are dropped (they would
    # otherwise become stray commas in the shared base normaliser).
    s = re.sub(r"([fghFGH])\s*\(\s*([^()]*?)\s*\)", r"\1 of \2", s)
    s = re.sub(r"\b((?:sine|cosine|tangent|secant|cosecant|cotangent|log|natural log|exponential))\s*\(\s*([^()]*?)\s*\)",
               r"\1 of \2", s)
    # Implicit product n(n+1) -> "times"; two-argument application R(x, y) -> "of".
    def _app(m):
        inner = m.group(2).strip()
        if "," in inner or re.fullmatch(r"[A-Za-z](?: (?:squared|cubed|sub [A-Za-z0-9]+|to the power [A-Za-z0-9]+))?", inner):
            return f"{m.group(1)} of {inner}"  # application R(x, y), phi(x), f(x squared)
        return f"{m.group(1)} times {inner}"    # implicit product n(n+1)
    s = re.sub(r"([A-Za-z])\s*\(([^()]*)\)", _app, s)
    s = s.replace("(", " ").replace(")", " ")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"(?<![A-Za-z])dx\b", "d x", s)                  # the differential
    s = re.sub(r"(?<![A-Za-z])d([A-Za-z])\b", r"d \1", s)
    s = re.sub(r"\b([A-Za-z])d([A-Za-z])\b", r"\1 d \2", s)  # glued differential: xdx -> x d x
    s = re.sub(r"\s+([,.;:])", r"\1", s)
    s = re.sub(r",\s*,", ",", s)
    return s.strip()


def verbalise_math(text):
    """Spoken-math pass, profile 2 only (see the block comment above). $...$ and $$...$$ spans are
    verbalised as units; bare non-ASCII math symbols (integral sign, pi, less-than-or-equal, ...)
    are mapped wherever they occur. Text with neither is returned unchanged."""
    if "$" not in text and "\\" not in text and not any(c in text for c in _MATH_UNI):
        return text

    def span(m):
        return " " + _verbalise_tex(m.group(1)) + " "

    t = re.sub(r"\$\$(.+?)\$\$", span, text, flags=re.S)
    t = re.sub(r"(?<![\w$])\$([^\s$\n][^$\n]*?)\$(?![\w$])", span, t)
    for ch, word in _MATH_UNI.items():
        if ch in t:
            t = t.replace(ch, f" {word} ")
    # Sub/superscript digit runs outside spans: x\u2082 -> x sub 2, x\u00b2 handled in _MATH_UNI.
    t = re.sub("([\u2080-\u2089]+)", lambda m: " sub " + "".join(
        str("\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089".index(c)) for c in m.group(1)), t)
    t = re.sub(r"\s{2,}", " ", t)
    t = re.sub(r"\s+([.?!;:])", r"\1", t)
    return t


def normalise(text, profile=1, subject=None):
    """Lesson prose -> text a speech engine reads correctly. Profile 1 is frozen (John's recordings
    depend on it byte for byte); profile 2 adds spell_numbers, the regnal-name guard and RESPELL.
    `subject` (a subject id) adds that subject's RESPELL_SUBJECT rules; None or a subject without
    rules gives exactly the text it gave before subject rules existed."""
    if profile >= 2:
        text = verbalise_math(text)
    t = _normalise_base(text, profile)
    if profile >= 2:
        t = spell_numbers(t)
    for level in sorted(RESPELL):
        if level <= profile:
            for pat, repl in RESPELL[level]:
                t = re.sub(pat, repl, t)
    rules = RESPELL_SUBJECT.get(subject) or {}
    for level in sorted(rules):
        if level <= profile:
            for pat, repl in rules[level]:
                t = re.sub(pat, repl, t)
    return t


def _normalise_base(text, profile=1):
    t = text.replace("\u2011", "-").replace("\u2010", "-").replace("\u202f", " ").replace("\u00a0", " ")
    for pat, rep in ABBREV:
        t = re.sub(pat, rep, t)
    t = t.replace("—", ", ").replace("–", " to ").replace(" - ", ", ")
    t = re.sub(r"\(([^)]*)\)", r", \1,", t)
    # Bible references: "John 3:16" -> "John 3, verse 16"; "3:16-18" -> "3, verses 16 to 18"
    t = re.sub(r"\b(\d{1,3}):(\d{1,3})\s?[-–]\s?(\d{1,3})\b", r"\1, verses \2 to \3", t)
    t = re.sub(r"\b(\d{1,3}):(\d{1,3})\b", r"\1, verse \2", t)
    # dates: "June 28, 1914" -> "June twenty-eighth, 1914" (Piper would say "June twenty-eight")
    t = re.sub(r"\b(January|February|March|April|May|June|July|August|September|October|November|December) "
               r"([1-9]|[12]\d|3[01])\b(?![,.]?\d)", lambda m: f"{m.group(1)} {ordinal(int(m.group(2)))}", t)
    # decades: 1990s -> nineteen nineties; 1800s -> eighteen hundreds
    t = re.sub(r"\b(1[1-9]\d0|20[0-2]0)s\b", lambda m: plural_decade(year_words(int(m.group(1)))), t)
    # bare 4-digit numbers 1100-1999 read as years ("fifteen hundred" is also natural for counts)
    t = re.sub(r"(?<![\d,.$])\b(1[1-9]\d\d)\b(?![,.]\d|\s*percent)", lambda m: year_words(int(m.group(1))), t)
    t = re.sub(r"(?<![\d,.$])\b(200\d)\b(?![,.]\d)", lambda m: year_words(int(m.group(1))), t)
    # Roman numerals after a capitalised word: World War II -> World War Two; Henry VIII -> Henry the Eighth
    def roman(m):
        word, rn = m.group(1), m.group(2)
        n = ROMAN[rn]
        if profile >= 2 and len(rn) == 1 and word not in CARDINAL_BEFORE_ROMAN and word not in REGNAL_NAMES:
            return m.group(0)   # a lone V or X after an ordinary word is a letter: "Let X be"
        return f"{word} {two(n).capitalize()}" if word in CARDINAL_BEFORE_ROMAN else f"{word} the {ordinal(n).capitalize()}"
    t = re.sub(r"\b([A-Z][a-z]+) (" + "|".join(sorted(ROMAN, key=len, reverse=True)) + r")\b(?![a-z])", roman, t)
    # science names with numerals: "RNA polymerase II", "photosystem II", "meiosis II", "type II diabetes"
    t = re.sub(r"\b(polymerase|photosystem|meiosis|type|phase|complex) (I{1,3}|IV)\b",
               lambda m: f"{m.group(1)} {two({'I': 1, 'II': 2, 'III': 3, 'IV': 4}[m.group(2)])}", t)
    # acronyms: spell letter by letter unless pronounced as a word
    def acro(m):
        w, s = m.group(1), m.group(2) or ""
        if w in ACRONYM_WORDS or w in ROMAN:
            return m.group(0)
        return " ".join(w) + (" " + s if s[:1].isdigit() else s)
    t = re.sub(r"\b([A-Z]{2,5})(s|\d{1,2})?\b", acro, t)   # NADH -> N A D H; FADH2 -> F A D H 2
    t = t.replace("&", " and ").replace("%", " percent").replace("+", " plus ").replace("=", " equals ")
    t = re.sub(r"[\"“”*_#`]", "", t)
    t = re.sub(r"\s+,", ",", t)
    t = re.sub(r",\s*,", ",", t)
    t = re.sub(r",\s*([.?!;:])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t)
    t = re.sub(r"\s+([.?!;:])", r"\1", t)
    return t.strip()


def speech_segments(md, profile=1, subject=None):
    """Markdown lesson -> [(text, pause_after_seconds)]. `profile` is the voice's normaliser profile;
    `subject` is the lesson's subject id, for its RESPELL_SUBJECT rules (pass it wherever it is known,
    or a subject's recordings will look stale or be rendered without its respellings)."""
    def normalise(t):   # every segment below goes through the same profile and subject rules
        return globals()["normalise"](t, profile, subject)
    lines = md.strip().splitlines()
    title = re.sub(r"^#\s+", "", lines[0]).strip()
    segs = [(normalise(title.rstrip(".") + "."), PAUSE_TITLE)]
    body = "\n".join(lines[1:])
    parts = re.split(r"^##\s+Key ideas\s*$", body, flags=re.M)
    prose = parts[0]
    for para in re.split(r"\n\s*\n", prose):
        para = " ".join(ln.strip() for ln in para.splitlines() if ln.strip())
        para = re.sub(r"^#+\s*", "", para)
        if para:
            segs.append((normalise(para), PAUSE_PARA))
    if len(parts) > 1:
        segs.append(("Key ideas.", PAUSE_KEY_HEAD))
        for ln in parts[1].splitlines():
            ln = ln.strip()
            if ln.startswith(("- ", "* ")):
                b = ln[2:].strip()
                if b and not b.endswith((".", "?", "!")):
                    b += "."
                segs.append((normalise(b), PAUSE_BULLET))
    if segs:
        segs[-1] = (segs[-1][0], PAUSE_END)
    return segs


# ---------------------------------------------------------------- engine worker (exactly one)
class Worker:
    """One long-lived synthesis process for one voice (model loaded once)."""

    def __init__(self, cfg):
        eng = ENGINES.get(cfg["engine"])
        if not eng:
            raise SystemExit(f"no engine {cfg['engine']!r} for voice {cfg['id']}; known: {', '.join(ENGINES)}")
        py = eng["python"]()
        for need in eng["needs"](cfg):
            if not os.path.exists(need):
                raise SystemExit(f"voice {cfg['id']}: model file not found: {need}")
        if not py or not os.path.exists(py):
            raise SystemExit(f"voice {cfg['id']}: no Python for the {cfg['engine']} engine ({py}); see docs/VOICE.md")
        self.cfg = cfg
        self.p = subprocess.Popen([py, "-B", os.path.join(HERE, eng["worker"])] + eng["argv"](cfg),
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                  text=True, bufsize=1)
        line = self.p.stdout.readline()
        try:
            ready = json.loads(line)
        except ValueError:
            ready = {}
        if not ready.get("ready"):
            raise SystemExit(f"{cfg['engine']} worker failed to start for voice {cfg['id']}")
        self.sample_rate = ready.get("sample_rate")

    def render(self, segments, out_wav, seed=None):
        """-> (seconds of audio, per-segment [speech seconds, words] or None if the engine does not report them)."""
        job = {"out": out_wav, "segments": segments}
        if seed is not None:
            job["seed"] = seed
        self.p.stdin.write(json.dumps(job) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError(f"{self.cfg['engine']} worker died")
        r = json.loads(line)
        if not r.get("ok"):
            raise RuntimeError(r.get("error"))
        return r["seconds"], r.get("segments")

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=30)
        except Exception:  # noqa: BLE001
            self.p.kill()
        finally:
            self.p.stdout.close()


class Listener:
    """One long-lived speech-recognition process (asr_worker.py) that hears each new recording back.
    submit() returns at once and collect() waits for the oldest job, so a page is checked on the CPU
    while the engine is already synthesizing the next one."""

    def __init__(self, model, threads=4):
        py = os.environ.get("SM_ASR_PYTHON") or sys.executable
        self.p = subprocess.Popen([py, "-B", os.path.join(HERE, "asr_worker.py"), model, str(threads)],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                  text=True, bufsize=1)
        try:
            ready = json.loads(self.p.stdout.readline())
        except ValueError:
            ready = {}
        if not ready.get("ready"):
            raise SystemExit(f"speech-recognition worker failed to start for model {model!r} (is faster-whisper "
                             f"installed for {py}, and the model downloaded if HF_HUB_OFFLINE is set? "
                             "see SM_ASR_PYTHON in docs/VOICE.md)")

    def submit(self, wav, spans):
        self.p.stdin.write(json.dumps({"wav": wav, "spans": spans}) + "\n")
        self.p.stdin.flush()

    def collect(self):
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError("speech-recognition worker died")
        r = json.loads(line)
        if not r.get("ok"):
            raise RuntimeError(r.get("error"))
        return r["texts"]

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=30)
        except Exception:  # noqa: BLE001
            self.p.kill()
        finally:
            self.p.stdout.close()


def spans_of(segs, report):
    """(start, end) seconds of each segment's speech in the WAV, from the worker's per-segment lengths."""
    t, out = 0.0, []
    for (_text, pause), (speech, _words) in zip(segs, report):
        out.append((round(t, 3), round(t + speech, 3)))
        t += speech + pause
    return out


def encode(wav, mp3, title, album, enc=None):
    """WAV -> mono MP3 at a modest, voice-independent loudness (-19 LUFS), so switching voices never jumps in level."""
    enc = enc or {"sampleRate": 22050, "bitrate": "40k", "filter": "loudnorm=I=-19:TP=-1.5:LRA=11"}
    tmp = mp3 + ".part.mp3"
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", wav,
           "-af", enc["filter"], "-ac", "1", "-ar", str(enc["sampleRate"]), "-codec:a", "libmp3lame",
           "-b:a", str(enc["bitrate"]), "-metadata", f"title={title}", "-metadata", f"album={album}",
           "-metadata", "artist=Subject Mastery", "-metadata", "copyright=(c) 2026 Daniel Bates / Bates LLC",
           tmp]
    subprocess.run(cmd, check=True, timeout=600)
    os.replace(tmp, mp3)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "default=noprint_wrappers=1:nokey=1", path], capture_output=True, text=True, check=True,
                         timeout=60).stdout
    return float(out.strip())


def free_gb():
    return shutil.disk_usage(os.path.expanduser("~")).free / 1e9


def busy_program():
    """The command line of a running program that matches SM_YIELD_TO, or None. Shells, interpreters
    and tools are ignored, so a script or editor that merely mentions the pattern does not count."""
    if not YIELD_TO:
        return None
    skip = {"zsh", "bash", "sh", "pgrep", "ps", "rsync", "node", "grep", "tail", "nohup", "claude"}
    out = subprocess.run(["ps", "-Ao", "comm=,args="], capture_output=True, text=True).stdout
    for line in out.splitlines():
        comm, _, args = line.strip().partition(" ")
        name = os.path.basename(comm).lower()
        if name in skip or name.startswith("python"):
            continue
        if re.search(YIELD_TO, line, flags=re.I):
            return (args.strip() or comm)[:80]
    return None


def wait_while_busy():
    """Block while a program named by SM_YIELD_TO is running."""
    waited = False
    while True:
        who = busy_program()
        if not who:
            break
        if not waited:
            log(f"waiting: {who} is running (SM_YIELD_TO)")
            waited = True
        time.sleep(60)
    if waited:
        log("resuming")


# ---------------------------------------------------------------- driver
def lessons_in(subject_id, modules=None):
    """(key, markdown path, subject title) for every lesson in tree order; `modules` picks top-level numbers."""
    with open(os.path.join(CONTENT, subject_id, "subject.json")) as f:
        s = json.load(f)
    for mi, top in enumerate(s["modules"], 1):
        if modules and mi not in modules:
            continue
        for path, m, _level in leaf_groups({"modules": [top]}):
            for ls in m["lessons"]:
                md = os.path.join(CONTENT, subject_id, "lessons", *path, ls["id"] + ".md")
                yield "/".join([subject_id, *path, ls["id"]]), md, s["title"]


def failed_tries(note, sha, tag):
    """How many tries an earlier run spent on this exact text and voice before giving up (0 = none)."""
    try:
        with open(note) as f:
            d = json.load(f)
        return int(d.get("attempts", 0)) if d.get("textSha256") == sha and d.get("voice") == tag else 0
    except (OSError, ValueError):
        return 0


def sidecar_ok(side, sha, tag, mp3):
    if not (os.path.exists(side) and os.path.exists(mp3)):
        return False
    try:
        with open(side) as f:
            d = json.load(f)
        return d.get("textSha256") == sha and d.get("voice") == tag
    except (OSError, ValueError):
        return False


def run(args):
    global LOG
    os.makedirs(LOGS, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    LOG = os.path.join(LOGS, f"tts-{time.strftime('%Y%m%d')}.log")
    ids = args.subjects or list(SUBJECTS)
    mods = None
    if args.modules:
        mods = set()
        for part in args.modules.split(","):
            a, _, b = part.partition("-")
            mods.update(range(int(a), int(b or a) + 1))
    cfg = find_voice(args.voice) if args.voice else default_voice()
    tag, out_dir, enc = voice_tag(cfg), audio_dir(cfg), encode_settings(cfg)
    todo = []
    item_retries = {}     # lesson key -> tries already spent in earlier runs (so new runs use new seeds)
    skipped_failed = 0
    for sid in ids:
        for key, md, album in lessons_in(sid, mods):
            if args.only and key not in args.only:
                continue
            if not os.path.exists(md):
                continue
            with open(md) as f:
                text = f.read()
            segs = speech_segments(text, cfg.get("normaliser", 1), sid)
            sha = text_hash(cfg, segs)
            mp3 = os.path.join(out_dir, key + ".mp3")
            side = os.path.join(out_dir, key + ".json")
            if not args.force and sidecar_ok(side, sha, tag, mp3):
                continue
            tries = failed_tries(side[:-5] + ".failed.json", sha, tag)
            if tries and not (args.retry_failed or args.force):
                skipped_failed += 1
                continue
            item_retries[key] = tries
            todo.append((key, segs, sha, mp3, side, album, text))
    if skipped_failed:
        log(f"note: {skipped_failed} page(s) failed the audio check earlier and are skipped; "
            f"--retry-failed tries them again with new seeds")
    total = len(todo)
    if args.limit and args.limit < total:
        todo = todo[:args.limit]
    log(f"tts start: {len(todo)} of {total} lesson(s) to render with {cfg['id']} ({tag}); "
        f"free disk {free_gb():.1f} GB")
    if not todo:
        return
    ctx = {"cfg": cfg, "tag": tag, "enc": enc, "todo": todo, "prior": item_retries, "done": 0}
    t_run = time.time()
    if (cfg.get("check") or {}).get("asr"):
        failed, retakes = render_checked(ctx)
        tail = f", {retakes} segment retake(s), {failed} page(s) failed the audio check"
    else:
        failed = render_plain(ctx)
        tail = f", {failed} failed" if failed else ""
    log(f"tts end: rendered {ctx['done']}{tail} in {(time.time() - t_run) / 60:.0f} min; free disk {free_gb():.1f} GB")


def encode_page(ctx, item, wav):
    """Encode a finished page WAV to its MP3 (blocking; render_checked runs it on a side thread)."""
    _key, _segs, _sha, mp3, _side, album, text = item
    os.makedirs(os.path.dirname(mp3), exist_ok=True)
    encode(wav, mp3, re.sub(r"^#\s+", "", text.splitlines()[0]).strip(), album, ctx["enc"])


def publish(ctx, item, wav, raw, t0, extra=None, heard=""):
    """Encode a finished page WAV, write its sidecar, and clear any earlier failure note."""
    encode_page(ctx, item, wav)
    record(ctx, item, raw, t0, extra, heard)


def record(ctx, item, raw, t0, extra=None, heard=""):
    """After a page's MP3 exists: write its sidecar, clear any earlier failure note, log it."""
    key, segs, sha, mp3, side, album, text = item
    cfg = ctx["cfg"]
    dur = duration(mp3)
    if not 0 < dur <= 600:   # the ten-minute page rule holds for every voice
        log(f"  WARNING {key}: {dur:.0f}s is outside the ten-minute page rule; build.py will refuse it")
    words = len(re.findall(r"[A-Za-z0-9']+", " ".join(s for s, _ in segs)))
    sidecar = {"key": key, "durationSec": round(dur, 2), "voice": ctx["tag"], "voiceId": cfg["id"],
               "textSha256": sha, "words": words, "bytes": os.path.getsize(mp3),
               "rendered": time.strftime("%Y-%m-%d %H:%M:%S")}
    sidecar.update(extra or {})
    with open(side, "w") as f:
        json.dump(sidecar, f, indent=1)
    note = side[:-5] + ".failed.json"
    if os.path.exists(note):
        os.remove(note)
    ctx["done"] += 1
    log(f"  {key}: {dur:.0f}s audio ({raw:.0f}s raw) {os.path.getsize(mp3) / 1e6:.2f} MB "
        f"in {time.time() - t0:.0f}s{heard} [{ctx['done']}/{len(ctx['todo'])}]")


def render_plain(ctx):
    """One job per page, no audio check: for engines that cannot drop or repeat words (Piper)."""
    worker = Worker(ctx["cfg"])
    failed = 0
    try:
        for item in ctx["todo"]:
            if free_gb() < MIN_FREE_GB + 0.5:
                log(f"STOP: free disk {free_gb():.1f} GB is near the {MIN_FREE_GB} GB floor")
                break
            t0 = time.time()
            wav = os.path.join(TMP, f"{uuid.uuid4().hex}.wav")
            try:
                raw, _report = worker.render(item[1], wav)
                publish(ctx, item, wav, raw, t0)
            except RuntimeError as e:
                failed += 1
                log(f"  FAILED {item[0]}: the engine could not render it ({e})")
            finally:
                if os.path.exists(wav):
                    os.remove(wav)
    finally:
        worker.close()
    return failed


def render_checked(ctx):
    """Segment by segment, each take heard back before it is used (voices with `check.asr`).

    The engine synthesizes one segment at a time. While it works on the next one, the listener
    (CPU) transcribes the last, and asr_check.judge_segment gives a verdict: "ok" keeps the take,
    "retry" or "fail" asks for another take with a new seed, up to `check.attempts`; the best take
    is kept. A segment that still fails gets a second opinion from a larger model when
    `check.second` names one. If it fails that too, the page is not published and a
    <key>.failed.json note records why. Pages overlap in the pipeline, so the engine never waits
    for the listener at a page boundary.
    """
    cfg, todo, prior = ctx["cfg"], ctx["todo"], ctx["prior"]
    check = cfg["check"]
    attempts_max = max(1, int(check.get("attempts", 3)))
    worker = Worker(cfg)
    listener = Listener(check["asr"], int(check.get("threads", 4)))
    second = None                       # a larger model, started only if a segment needs a second opinion
    seed0 = base_seed(cfg)
    lessons = iter(enumerate(todo))
    state = {}                          # lesson index -> its segments' best takes so far
    fresh = collections.deque()         # (lesson, segment, attempt) not yet tried
    again = collections.deque()         # retakes, served first
    pending = None                      # the take the listener is hearing now
    stats = {"failed": 0, "retakes": 0, "stopped": False, "synth": 0.0, "listen": 0.0}
    pool = concurrent.futures.ThreadPoolExecutor(max_workers=2)   # MP3 encoding, off the engine's path
    encoding = []                       # (future, lesson index, page WAV, raw seconds, sidecar extras, log note)

    def reap(wait=False):
        """Record every page whose MP3 has finished encoding (all of them when wait=True)."""
        for job in list(encoding):
            fut, li, page, raw, extra, heard = job
            if not (wait or fut.done()):
                continue
            encoding.remove(job)
            try:
                fut.result()
                record(ctx, state[li]["item"], raw, state[li]["t0"], extra, heard)
            except (RuntimeError, subprocess.SubprocessError, OSError) as e:
                give_up(li, f"could not encode it: {e}")
            finally:
                drop([page])

    def drop(paths):
        for p in paths:
            if p and os.path.exists(p):
                os.remove(p)

    def start_lesson():
        if stats["stopped"]:
            return False
        if free_gb() < MIN_FREE_GB + 0.5:
            log(f"STOP: free disk {free_gb():.1f} GB is near the {MIN_FREE_GB} GB floor")
            stats["stopped"] = True
            return False
        wait_while_busy()
        try:
            li, item = next(lessons)
        except StopIteration:
            stats["stopped"] = True
            return False
        n = len(item[1])
        state[li] = {"item": item, "best": [None] * n, "open": n, "t0": time.time(), "retakes": 0, "dead": False}
        fresh.extend((li, si, 0) for si in range(n))
        return True

    def take():
        while True:
            if again:
                task = again.popleft()
            elif fresh or start_lesson():
                task = fresh.popleft()
            else:
                return None
            if not state[task[0]]["dead"]:
                return task

    def give_up(li, why, si=None, heard=""):
        st = state[li]
        st["dead"] = True
        stats["failed"] += 1
        key, segs, sha, _mp3, side, _album, _text = st["item"]
        drop(b["wav"] for b in st["best"] if b)
        os.makedirs(os.path.dirname(side), exist_ok=True)
        with open(side[:-5] + ".failed.json", "w") as f:
            json.dump({"key": key, "voice": ctx["tag"], "textSha256": sha, "attempts": prior.get(key, 0) + attempts_max,
                       "segment": si, "why": why, "script": segs[si][0][:300] if si is not None else "",
                       "heard": heard[:300], "when": time.strftime("%Y-%m-%d %H:%M:%S")}, f, indent=1)
        log(f"  FAILED {key}: not published ({why}" + (f", segment {si + 1} of {len(segs)}" if si is not None else "") + ")")

    def synth(task):
        li, si, attempt = task
        st = state[li]
        text = st["item"][1][si][0]
        wav = os.path.join(TMP, f"{uuid.uuid4().hex}.wav")
        seed = seed0 + si + 100003 * (attempt + prior.get(st["item"][0], 0))
        t = time.time()
        try:
            seconds, _report = worker.render([[text, 0]], wav, seed)
        except RuntimeError as e:
            drop([wav])
            give_up(li, f"the engine could not render it: {e}", si)
            return None
        finally:
            stats["synth"] += time.time() - t
        return (li, si, attempt, wav, seconds)

    def finish(li):
        st = state[li]
        item = st["item"]
        page = os.path.join(TMP, f"{uuid.uuid4().hex}.wav")
        frames = rate = 0
        try:
            with wave.open(page, "wb") as out:
                for (_text, pause), part in zip(item[1], st["best"]):
                    with wave.open(part["wav"], "rb") as w:
                        if not rate:
                            rate = w.getframerate()
                            out.setnchannels(1)
                            out.setsampwidth(2)
                            out.setframerate(rate)
                        out.writeframes(w.readframes(w.getnframes()))
                        frames += w.getnframes()
                    n = int(rate * float(pause))
                    out.writeframes(bytes(n * 2))
                    frames += n
            summary = asr_check.page_summary(st["best"])
            extra = {"seed": seed0, "check": {"asr": check["asr"], "wer": summary["wer"], "retakes": st["retakes"],
                                              "blemishes": summary["blemishes"]}}
            notes = [{"segment": i, "why": v["why"], "script": item[1][i][0][-80:], "heard": v["heard"][-80:]}
                     for i, v in enumerate(st["best"]) if v["verdict"] == "retry"]
            if notes:
                extra["check"]["notes"] = notes   # what the listener still heard differently, for review
            heard = f", heard back {summary['wer']}% off" + (f", {st['retakes']} retake(s)" if st["retakes"] else "") \
                + (f", {summary['blemishes']} blemish(es) kept" if summary["blemishes"] else "")
            encoding.append((pool.submit(encode_page, ctx, item, page), li, page, frames / max(1, rate), extra, heard))
        except BaseException:
            drop([page])
            raise
        finally:
            drop(b["wav"] for b in st["best"] if b)
            st["best"] = []

    def settle(p):
        nonlocal second
        li, si, attempt, wav, seconds = p
        st = state[li]
        t = time.time()
        heard = listener.collect()[0]
        stats["listen"] += time.time() - t   # time the engine stood idle waiting for the listener
        if st["dead"]:
            drop([wav])
            return
        text = st["item"][1][si][0]
        v = dict(asr_check.judge_segment(text, heard), wav=wav, seconds=seconds, heard=heard)
        best = st["best"][si]
        if best is None or asr_check.rank(v) < asr_check.rank(best):
            if best:
                drop([best["wav"]])
            st["best"][si] = best = v
        else:
            drop([wav])
        if v["verdict"] != "ok" and attempt + 1 < attempts_max:
            st["retakes"] += 1
            stats["retakes"] += 1
            again.append((li, si, attempt + 1))
            return
        if best["verdict"] == "fail" and check.get("second"):
            if second is None:
                second = Listener(check["second"], int(check.get("threads", 4)))
            second.submit(best["wav"], [(0, best["seconds"])])
            heard2 = second.collect()[0]
            v2 = asr_check.judge_segment(text, heard2)
            if v2["verdict"] != "fail":
                log(f"  {st['item'][0]} segment {si + 1}: passed on a second listen ({check['second']})")
                best.update(v2, heard=heard2)
        if best["verdict"] == "fail":
            give_up(li, best["why"], si, best["heard"])
            return
        st["open"] -= 1
        if st["open"] == 0:
            try:
                finish(li)
            except (RuntimeError, OSError) as e:
                give_up(li, f"could not assemble it: {e}")

    try:
        while True:
            task = take()
            current = synth(task) if task else None
            if pending:
                settle(pending)
                pending = None
            if current:
                listener.submit(current[3], [(0, current[4])])
                pending = current
            reap()
            if not task and not pending and not again and not fresh and stats["stopped"]:
                break
        reap(wait=True)
    finally:
        worker.close()
        listener.close()
        if second:
            second.close()
        pool.shutdown(wait=True)
        for st in state.values():
            drop(b["wav"] for b in st["best"] if b)
        drop(job[2] for job in encoding)
    log(f"time: {stats['synth']:.0f}s synthesizing, {stats['listen']:.0f}s waiting for the listener")
    return stats["failed"], stats["retakes"]


# ---------------------------------------------------------------- speech-recognition helpers (voice_compare.py)
def _wer(ref, hyp):
    r = re.findall(r"[a-z0-9']+", ref.lower())
    h = re.findall(r"[a-z0-9']+", hyp.lower())
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev = cur
    return d[len(h)] / max(1, len(r))


def _whisper(path):
    """Transcribe with Groq's free whisper-large-v3 (key from secrets.json/env; never printed)."""
    import urllib.request
    import llm
    key = llm._secret("GROQ_API_KEY")
    boundary = uuid.uuid4().hex
    with open(path, "rb") as f:
        audio = f.read()
    body = b"".join([
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"model\"\r\n\r\nwhisper-large-v3\r\n".encode(),
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"language\"\r\n\r\nen\r\n".encode(),
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\n"
        f"Content-Type: audio/mpeg\r\n\r\n".encode(), audio, f"\r\n--{boundary}--\r\n".encode()])
    req = urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions", data=body, method="POST",
                                 headers={"Authorization": f"Bearer {key}", "User-Agent": llm.UA,
                                          "Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["text"]


def list_voices():
    for v in load_voices():
        n = 0
        for _, _, fs in os.walk(audio_dir(v)):
            n += sum(1 for f in fs if f.endswith(".mp3"))
        print(f"{v['id']:12} {v['status']:9} {voice_tag(v):36} {n:5} recordings  {site_prefix(v)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("subjects", nargs="*")
    ap.add_argument("--only", action="append")
    ap.add_argument("--modules", help="module numbers, e.g. 1 or 1-3 or 1,4")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--voice", help="voice id from voices.json (default: the first active voice)")
    ap.add_argument("--limit", type=int, default=0, help="render at most this many lessons, then stop")
    ap.add_argument("--retry-failed", action="store_true",
                    help="try pages that failed the audio check in an earlier run again, with new seeds")
    a = ap.parse_args()
    if a.subjects and a.subjects[0] == "speak":
        cfg = find_voice(a.voice) if a.voice else default_voice()
        m = re.search(r"([^/\\]+)[/\\]lessons[/\\]", os.path.abspath(a.subjects[1]))   # .../<subject>/lessons/...
        with open(a.subjects[1]) as f:
            for s, p in speech_segments(f.read(), cfg.get("normaliser", 1), m.group(1) if m else None):
                print(f"[{p}] {s}\n")
        return
    if a.subjects and a.subjects[0] == "voices":
        list_voices()
        return
    run(a)


if __name__ == "__main__":
    main()
