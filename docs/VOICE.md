# Narration voices

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved. · help@batesai.org · https://batesai.org

_Decided 2026-11-30, after Daniel asked for "high quality voices". The earlier record (how John was
chosen among the Piper voices on 2026-10-02, with the Piper licence table) is kept in
`archive/2026-11-29/VOICE_2026-10-02_piper_john.md`._

## Decision

| Voice | Role | Engine and model | Why |
|---|---|---|---|
| **Hadley** (US, female) | Default narrator | Phonon 31m (`gradium/phonon-31m-en`) through `ptts` 0.8.0 | Highest predicted naturalness of eight Phonon voices, low error, calm pace |
| **Trevor** (US, male) | Second voice, chosen in the player | Same | Lowest error of the male voices at a moderate pace |
| **John** (US, male) | Legacy: plays wherever the new voices have not recorded a page yet, and stays selectable | Piper `en_US-john-medium` | Every page recorded before 2026-11-30 |

The registry is `pipeline/voices.json`; its order is the default preference. The data contract is
docs/CONTRACT.md "Narration voices (v4)".

## Measurements (2026-11-29/30, this Mac: M1, 8 GB, busy with other work)

Same five lessons for every voice (theology with King James quotations, glycolysis, a calculus
lesson read in words, an economics lesson, Mesopotamia), rendered with `pipeline/voice_compare.py`,
which uses the production worker, normaliser, pauses and MP3 encoding. One take per page, no retakes.

| Voice | Heard-back error %, mean of 5 | Pages with a skip or repeat | UTMOS (predicted naturalness, 1 to 5) | Words/min | Speed |
|---|---:|---:|---:|---:|---:|
| **Hadley** (Phonon) | 1.57 | 0 of 5 | **4.49** | 157 | 13 to 14x realtime |
| Harper (Phonon) | 2.00 | 1 of 5 | 4.48 | 170 | 9 to 15x |
| Delia (Phonon) | 2.28 | 1 of 5 | 4.45 | 162 | 11 to 12x |
| Everly (Phonon) | 2.45 | 1 of 5 | 4.44 | 159 | 11 to 12x |
| Easton (Phonon) | 1.51 | 0 of 5 | 4.43 | 181 | 11x |
| **Trevor** (Phonon) | **1.52** | 0 of 5 | 4.42 | 160 | 12x |
| Preston (Phonon) | 1.72 | 0 of 5 | 4.41 | 162 | 11 to 15x |
| Miles (Phonon) | 1.56 | 0 of 5 | 4.38 | 168 | 11 to 13x |
| **John** (Piper, the existing recordings) | 4.77 | (whole-file check) | 4.02 | 130 | n/a |

- **Heard-back error**: local Whisper `base.en` transcribes the recording and `asr_check.py` compares it
  with the script after evening out spelling ("19th" and "nineteenth", "NADH" and "N A D H"). Much of
  what remains is Whisper mishearing rare words (adenosine triphosphate, ceteris paribus, Ur-Nammu), so
  read it as a comparison between voices, not as an absolute. John's figure is from whole-file
  transcription, which is slightly less forgiving than the per-segment method used for the others.
- **UTMOS** (`utmos22_strong`) is a model's guess at a listener's rating, on six ten-second clips of
  each published MP3. It is a proxy. **Nobody has listened yet**: Daniel should compare the voices by
  ear (below) and say if he prefers another pair.
- **Skips and repeats are real.** Three of forty Phonon pages had one in a single take (29 extra words
  twice, 5 dropped words once). Phonon is autoregressive, and its vendor confirms word-level glitches on
  the 31m model. That is why production does not publish single takes (next section).
- Phonon reads about 20% faster than John at a natural pace, so pages are shorter (longest 392 s
  against 471 s), comfortably inside the ten-minute rule.

## The audio check (why a page can be trusted)

`pipeline/tts.py` renders a checked voice one segment (title, paragraph, bullet) at a time:

| Step | What happens |
|---|---|
| 1. Synthesize | The engine (GPU) speaks one segment with seed `base + segment + 100003 × attempt`. |
| 2. Hear it back | `asr_worker.py` (faster-whisper `base.en`, CPU) transcribes that take while the engine starts the next segment. |
| 3. Judge | `asr_check.judge_segment`: **fail** = silence, 5+ script words in a row not heard, 6+ extra words in a row, or over 30% different. **retry** = a blemish: a stray sound after the last word, a cut-off last word, 2+ words dropped or added, a short heading not heard exactly. |
| 4. Retake | Anything but "ok" is taken again with a new seed, up to 3 tries. The best take is kept. |
| 5. Second opinion | A segment that still fails is heard by `small.en`. If that passes, it is kept. |
| 6. Publish or withhold | If it still fails, the whole page is withheld (`<key>.failed.json` says why) and the next voice in the registry reads that page. Blemishes never withhold a page; they are listed in the sidecar (`check.notes`). |

Sidecars record `check: { asr, wer, retakes, blemishes, notes? }`. `tts.py --retry-failed` tries
withheld pages again with unused seeds. Piper cannot drop or repeat words and has no check.

## Text normalisation (profile 2)

Phonon reads plain words well and guesses at everything else, so profile-2 voices are sent words only.
`tts.spell_numbers` spells every number (ordinals, decades, years, decimals, money, thousands,
letter-digit codes such as G3P, p53, COVID-19). Phonon's own word rewrites are **off**
(`"rewrites": "none"`), because they read 1054 as "1 thousand 54" and turn "the Sun." into "the Sunday"
(44 places in this library). Profile 1 is frozen: John's recordings hash its exact output.
`RESPELL` in `tts.py` is the place for pronunciation respellings once a mispronunciation is confirmed
by ear; it is empty today. Respellings for one subject go in `RESPELL_SUBJECT` (below).

### Subject respellings (Koine Greek, 2026-12-18)

**Why per subject.** The freshness hash covers the normalised text, so a global `RESPELL` entry for
"logos" or "theos" would make every published philosophy and biblical studies recording stale.
`RESPELL_SUBJECT = {"koine-greek": {2: [...]}}` runs after the global rules, only when
`normalise(text, profile, subject)` / `speech_segments(md, profile, subject)` get that subject id.
Every caller that knows the subject passes it: `tts.py` (render and `speak`), `build.py` (freshness;
it must match `tts.py` or every Koine Greek page looks stale), `voice_compare.py`, `tools/asr_diff.py`,
`tools/adopt_audio.py`. With no subject, or another subject, the output is byte-identical to before
(checked on all 5,288 other-subject lesson/profile pairs; `pipeline/tests/test_respell.py`).

**Scheme.** Erasmian, as module m01 teaches it: eta "ay", epsilon "eh", omega "oh", omicron "o",
alpha "ah", iota "ee", upsilon "oo", ai "eye" (after a consonant an English word: my, tie, sigh, kye),
ei "ay", oi "oy", ou "oo", au "ow", eu "ew", chi "k", phi "f", gamma before e or i "gh", gamma before
gamma or kappa a nasal. Lowercase ASCII syllables separated by spaces; a closed omicron that would read
as an English word is written "aw" (ton "tawn", hon "hawn", luson "loo sawn"). The plain transliteration
drops the eta/omega marks, so each entry was spelled from the Greek word, not from the letters.
Two lists in `tts.py`:
- `KOINE_GREEK_WORDS` (481 words, before capitalized forms are added): Greek wherever they occur in the subject, e.g. Koine "koy nay",
  hemera "hay meh rah", erchomai "er ko my", ginetai "ghee neh tie", theos "theh oss".
- `KOINE_GREEK_CONTEXT` (35 regexes): words that are also English (he, to, me, te, en, an, ton, phone,
  pan, sun, nun, ego...) are respelled only in the phrases where the lesson quotes Greek: "he hemera",
  "the feminine article he", "en arche en ho logos" (the verb en is "ayn", the preposition stays),
  "me genoito", "te phone". They run first, on the plain spelling.
Left as written because the voice already reads them acceptably: eimi, kai, mou, logos, lego, echo,
gar, ho, men, ek, the preposition en. Capitalised MAI, SAI, TAI... stay letter-by-letter on purpose.

**How it was checked.** Test sentences only, rendered with Hadley to /tmp and heard back with
faster-whisper base.en and small.en. Raw, Koine is heard as "coin", phone as "phone", ouden as
"you'd in"; respelled, "koiné", "phoné", "uden". Spaced syllables beat hyphenated ones on 6 of 8
contested words (agathe, genoito, egeneto: hyphens made the voice read "eh-gheh" as the letters
"A G"); on the rest they tied. "gheh" not "geh" (heard as the letter G); "tawn" not "ton" (heard as
"tonne"). Unsure: theos "theh oss" is heard as "the oss"; the voice may say "thuh".

**Audio check caveat.** Respelling turns one Greek word into 2 to 5 script words, and Whisper hears
fewer, so a long quoted phrase can count as "5+ script words not heard". On three Greek-dense
paragraphs the segment word error went from about 10-15% (raw) to 18-22% (spaced), and one
paragraph (John 15:7 quoted in Greek) failed base.en with 5 missing words. Respelling with the
syllables joined ("haymehrah") kept the error near the raw level but read worse (theos, pisteuo,
egeneto). Before rendering the subject, either judge Koine Greek segments against the text with the
respelled spans collapsed, or accept that a few pages may be withheld for a manual listen.

**Add a word.** Spell it from the Greek with the scheme above and add it to `KOINE_GREEK_WORDS`
(or a phrase regex to `KOINE_GREEK_CONTEXT` if it is also an English word); render a test sentence
to /tmp and hear it back; then compare `speech_segments` for every other subject before and after
(they must not change). Changing an entry makes that subject's recordings stale, by design.

**2026-12-30, rewritten modules 1 to 4.** The rewrite of Koine Greek modules 1 to 4 to the lesson
standard brought about 150 new forms (tables of luo, grapho, krino, meno, leipo, the perfect leluka,
article forms such as ta, tas, tous and hai). They are in `KOINE_GREEK_WORDS` under the dated
comment, and `KOINE_GREEK_CONTEXT` gained phrase rules for syllables read one at a time
(an, thro, pos; di, kai, o, su, ne; pi, steu and o) and for stems that are English words (kale, lip,
ap, di, ti, the mi verbs, lepta duo). Each lowercase key now also matches its capitalized form, since
a sentence can open with a Greek word. `speech_segments` for all 2,643 lessons in other subjects is
unchanged (checked by hash before and after). Not yet heard: render a few of these pages and listen
before the subject is re-narrated; any word that sounds wrong is fixed here, not in the lesson.
The rewrites of modules 5 to 12 added more forms the same way, as the next two paragraphs record.

**2026-12-30, rewritten modules 5 to 8.** Modules 5 to 8 (third declension, pronouns and
prepositions, middle and passive, participles) added about 230 forms under their own dated comment,
generated with the same Erasmian scheme (eta as ay, omega as oh, ai as eye, chi as k, final -os as
oss). New context rules cover Greek words that are also English words in the phrases these lessons
use: to, he, on, me, se, en, di, ton, ten, sun, pan, id, par and ago. Latin se is read as say, and
the English "the sun" is left alone. The dictionary now holds 704 lowercase forms. `speech_segments`
for the 2,643 lessons in other subjects is again unchanged, checked by hashing them before and after.

**2026-12-30, rewritten modules 9 to 12.** Modules 9 to 12 (subjunctive, imperative and optative,
relative clauses and advanced syntax, reading John, and the tools of study) added about 225 forms
under their own dated comment, plus a few stems the lessons name on their own (phag, nomis, stal,
ble, mein, thea, omai, menos, ete). New context rules read the Greek negative me as may (me
genoito, ou me, hina me, ean me, "The me expects no") while English "me" (Touch me not, Abide in
me) is left alone; the particle an as ahn after hos, heos, hosa, ho ti and ouk; the verb en as ayn
in John 1:1 and in sentences that discuss it, while the preposition en stays en; and he, ten, ton,
to, on, par, all, ti, te and ha in the Greek phrases these lessons quote. The dictionary now holds
928 lowercase forms. Voice text for modules 1 to 8 is unchanged word for word, and `speech_segments`
for the 2,643 lessons in other subjects is unchanged, checked by hashing before and after.

### Subject respellings (Biblical Hebrew, 2026-12-30)

`RESPELL_SUBJECT["biblical-hebrew"]` works the same way as the Koine Greek entry and was added with the
rewrite of Biblical Hebrew modules 1 to 4 to the lesson standard. **Scheme:** modern Israeli values, as
modules 1 and 2 teach them: a "ah", e "eh" (closed "e"), i "ee", o "oh", u "oo", ch and kh "kh", q "k",
waw "v", ts "ts", ay "eye" (after a consonant an English word: haytah "high tah", vayhi "vie hee"),
ey "ay". Doubled letters are read single, as modern speakers say them (hashshamayim "hah shah mah
yeem"), and a final h after a vowel is silent. The course's plain transliteration is already spelled for
the ear, so the entries in `BIBLICAL_HEBREW_WORDS` (about 300 lowercase forms, 600 with capitals) were
generated by one rule set (syllables split before a single consonant and between two) and read over by
hand; the generator is `tools/hebrew_respell.py`, which can be re-run for new words: tokenise ch, kh, sh, ts as one consonant,
collapse doubled consonants, treat a y after a vowel and not before one as a glide, split syllables,
map each vowel as above. `BIBLICAL_HEBREW_CONTEXT` respells three transliterations that are also English
words only where the lesson means the Hebrew: the letter he ("hay") in lists of letter names and after
the, a, final, letter, with, sounded and similar words (the pronoun he in English glosses and in King
James quotations stays "he"); the letter sin ("seen") beside shin or samekh; and am, people. Left as
written because the voice reads them acceptably: aleph, bet, resh, tet, mem, torah, elohim, amen, ben,
dam, em, el, et, hem, rosh, eden and the English names. Greek words quoted in these lessons take their
Koine Greek values. **Checks:** spot sentences read over; `speech_segments` for all 5,282 lesson and
profile pairs in other subjects unchanged (compared against the previous `tts.py`); a test in
`pipeline/tests/test_respell.py` pins the letter he against the pronoun. Not heard yet: no voice or
speech recognition was available in the workspace, so render a few Hebrew pages and listen before the
subject is re-narrated, above all for kh (the voice may say a plain k) and for the stress, which the
respelling does not mark. **Modules 5 to 8** (2026-12-30) added about 340 forms under their own dated
comment: the stem names (qal "kahl", niphal "nif ahl", piel "pee ell", pual "poo ahl", hiphil "hif eel",
hophal "hof ahl", hitpael "heet pah ell"), paradigm forms, pronoun and preposition suffixes, and the
diphthongs ei "ay" (divrei "deev ray", beit "bayt") and ai "eye" (avotai "ah voh tie"). New context
rules, each tied to the lesson's own wording, respell the suffixes am and an, the Hitpael syllable hit,
the preposition be, the pronoun at, me as a form of min, and more uses of the letter he; the English
words be, an, at, hit, me and he stay English elsewhere. Checks as before: every other subject's
`speech_segments` unchanged, the m05 to m08 changes read over word by word, and a test pins be, an,
at, hit and me against their English uses. Modules 9 to 12 (narrative verbs, word order, clauses, Genesis 1 and reading tools) added 189 more forms, among them the vayiqtol verbs such as vayavdel and vayiqra, and a few names from the grammars, Kautzsch as kowtch and Koehler as ker ler. Their context rules catch Hebrew words that are spelled like English ones only in the sentences that use them as Hebrew: the particle she, or as light in rau or gadol, even as stone, bar and var in Psalm 2:12, sham as there, yam, the vowel u, ba and lu. The English words she, or, even, bar and you stay English, and a test pins both. The same comparison of every lesson before and after found no change outside Biblical Hebrew. The tool that makes the first draft of each spelling is tools/hebrew_respell.py; every entry it makes is read by hand before it goes in.

## Licences (checked 2026-11-29 from the primary sources, by a researcher and an independent verifier)

| Part | Licence | Evidence |
|---|---|---|
| Phonon 31m weights, tokenizer, voices | Apache-2.0 | Model card: "The weights, tokenizer and voices in this repository are released under Apache 2.0, which allows commercial use"; the repo's LICENSE file is the Apache 2.0 text; voice catalogue card `license: apache-2.0` (https://huggingface.co/gradium/phonon-31m-en, https://huggingface.co/gradium/phonon-voices) |
| `ptts` runtime | MIT OR Apache-2.0 | PyPI `license_expression`; LICENSE-MIT and LICENSE-APACHE in https://github.com/gradium-ai/xn-ptts |
| faster-whisper, Whisper `base.en` / `small.en` (the listener) | MIT | Used locally as a tool; no audio leaves the machine |
| John (Piper) | Voice public domain; Piper runtime GPL-3.0-or-later (a separate tool) | Archived VOICE record and NOTICE |

**Never use the Phonon 40m models**: they are CC BY-NC 4.0. `phonon_worker.py` refuses them.

Honest gaps: Gradium does not say who the catalogue voices are or what the model was trained on, and
Phonon builds on Kyutai's Pocket TTS, whose own paper lists some non-commercial training corpora. The
licence grant is explicit and unconditional; the provenance is undocumented, as it is for every small
open model surveyed. The model card asks that listeners be told speech is synthetic: the About page and
every voice credit say narration is AI-generated. This is a reading of the licence texts, not legal advice.

## How to render

```sh
# once: a small environment for the engine (kept outside the repo and outside any synced folder)
uv venv --python 3.12 $SM_BUILD/venvs/ptts && uv pip install --python $SM_BUILD/venvs/ptts/bin/python ptts==0.8.0 numpy
# the listener needs faster-whisper in the Python that runs tts.py (or set SM_ASR_PYTHON)

export SM_BUILD=<workspace> SM_AUDIO_ROOT=<audio masters> SM_CONTENT_DIR=<repo>/content HF_HOME=$SM_BUILD/hf
python3 -B pipeline/tts.py voices                      # the registry and how many recordings each voice has
python3 -B pipeline/tts.py --voice hadley economics    # one subject; finished pages are skipped
python3 -B pipeline/voice_compare.py --out <dir> --voices hadley,trevor <lesson key> ...   # measure voices
python3 -B pipeline/voice_compare.py --out <dir> --mos --report
```

| Setting | Meaning |
|---|---|
| `SM_AUDIO_ROOT` | Masters: `<root>/<voice id>/<lesson key>.mp3` + `.json`. Keep it on a local disk; Google Drive stalls reads for minutes while it syncs (seen twice on 2026-11-29/30). Mirror to Drive afterwards. |
| `SM_PHONON_PYTHON`, `SM_PHONON_DEVICE` | Engine Python (default `$SM_BUILD/venvs/ptts/bin/python`) and `metal` or `cpu`. Metal with f32 weights ran 14.7x realtime here; CPU needs `"quant": "q8"` (12.8x). Two Metal processes at once are no faster than one. |
| `SM_ASR_PYTHON` | Python with faster-whisper (default: the one running `tts.py`). 4 threads is fastest on an M1 (8 is three times slower). |
| `SM_YIELD_TO` | A regex of program names; while one runs (a game), the render waits. |
| `HF_HOME` | Where the model, voices and Whisper models are downloaded (about 0.7 GB). |

The check uses two listener models: `base.en` for every page and `small.en` only when a segment fails the
first listen. With `HF_HUB_OFFLINE=1` both must already be in `HF_HOME`, or the render stops at the first
failing segment (seen 2026-12-14). Leave that variable unset on a fresh machine.

Measured cost on this Mac: about 55 seconds a page while other work was running, so about 15 hours a
voice for 995 pages. The time is the engine's; the listener and the encoder run beside it.

## Add or change a voice

1. Add it to `pipeline/voices.json` as `"status": "candidate"` (never published) and measure it with
   `voice_compare.py` on the five lessons above. The eight Phonon voices tried are still listed there.
2. To publish, set `"status": "active"` and place it where it belongs in the order. `minSubjectCoverage`
   (0.95 for Hadley and Trevor) holds a voice back from a subject until it has read nearly all of it, so
   listeners never get a patchwork of voices inside one subject.
3. Voice ids are permanent once published. Anything audible goes in `settings` (it changes the
   freshness hash and so re-renders); device, threads and seed go in `runtime`.

## More voices (2026-12-09)

Daniel asked for more high-quality voices. Installed and active in `pipeline/voices.json`:

| Voice | Heard-back error % (5 lessons) | UTMOS | Skips in 5 lessons | Licence |
|---|---:|---:|---:|---|
| Easton (Phonon 31m) | 1.51 | 4.43 | 0 of 5 | Apache-2.0 (weights and voice) |
| Harper (Phonon 31m) | 2.00 | 4.48 | 1 of 5 | Apache-2.0 (weights and voice) |

Both load and synthesize on this Mac (`ptts` 0.8.0, pinned repo revision 92741c5). The voice
files come from `gradium/phonon-voices`, which is downloaded once on first use. Their measurements
are the 2026-11-29 ones above. Nobody has listened yet.

Still to do for each: render the full library (about 1,032 pages, roughly 15 to 20 hours of engine
time on this Mac) with the audio check, then publish a subject once the voice has read at least 95% of
it. Order in the registry is Hadley, Trevor, Easton, Harper, John, so Hadley stays the default.

Looked at and not adopted:

| Option | Finding |
|---|---|
| Voxtral TTS (Mistral, open weights, March 2026) | 4B parameters: too large for 8 GB of memory alongside the audio check. Licence not checked. |
| Qwen3-TTS | Licence terms not confirmed in this search; about 10 languages. Not tried. |
| Kokoro-82M | Still the fallback if Phonon disappoints by ear (see below). |

## Other pathways considered

| Option | Verdict (2026-11-29) |
|---|---|
| Kokoro-82M v1.0 (Apache-2.0) through mlx-audio | The safest against skipped words (not autoregressive) and the best documented. Lower human-preference score than Phonon (Speech Arena Elo 1061 against 1108), best male voices graded C+ by its author, a StyleTTS2 disclosure condition, and voice provenance tied to commercial presets. The fallback if Phonon disappoints by ear. Install: `uv pip install mlx-audio==0.6.8 "misaki[en]==0.9.4"` plus the spaCy `en_core_web_sm` wheel; not `kokoro-onnx` (near realtime only on an M1). |
| Supertonic 3 | Archived upstream; OpenRAIL-M requires a machine-generated notice; speed on an M1 uncertain. |
| KittenTTS 2 Mini | Apache-2.0 but two weeks old, no independent evaluation, undisclosed Kokoro-like lineage. |
| Kyutai Pocket TTS | Not usable: its paper lists non-commercial training data. |
| Chatterbox, NeuTTS, Qwen3-TTS, VibeVoice, Orpheus, Dia, Zonos, F5-TTS and others | Too slow or too large for an 8 GB M1, or non-commercial. |
| Cloud voices | Every clearly better one costs more than the 50 USD approval line for about 6 million characters: OpenAI tts-1 about 90, Inworld 90 to 150, Google Chirp 3 HD about 150, ElevenLabs 240 to 480 (prices as fetched 2026-11-29; output terms not reviewed). Daniel decides. |
| A human listening pass | Still the missing step. Samples of all eight Phonon voices and John on the same five lessons are in the build workspace under `voice-compare/<voice>/`. |
