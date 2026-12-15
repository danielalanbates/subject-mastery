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
MIN_FREE_GB = 9.0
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


def normalise(text, profile=1):
    """Lesson prose -> text a speech engine reads correctly. Profile 1 is frozen (John's recordings
    depend on it byte for byte); profile 2 adds spell_numbers, the regnal-name guard and RESPELL."""
    t = _normalise_base(text, profile)
    if profile >= 2:
        t = spell_numbers(t)
    for level in sorted(RESPELL):
        if level <= profile:
            for pat, repl in RESPELL[level]:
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
    return t.strip()


def speech_segments(md, profile=1):
    """Markdown lesson -> [(text, pause_after_seconds)]. `profile` is the voice's normaliser profile."""
    def normalise(t):   # every segment below goes through the same profile
        return globals()["normalise"](t, profile)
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
            segs = speech_segments(text, cfg.get("normaliser", 1))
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
        with open(a.subjects[1]) as f:
            for s, p in speech_segments(f.read(), cfg.get("normaliser", 1)):
                print(f"[{p}] {s}\n")
        return
    if a.subjects and a.subjects[0] == "voices":
        list_voices()
        return
    run(a)


if __name__ == "__main__":
    main()
