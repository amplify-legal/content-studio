#!/usr/bin/env python3
"""Read the words of a cut and name the faults a silence check cannot see.

    python3 scripts/cut_words_check.py kept-words.json                          before a render: the words you mean to keep
    python3 scripts/cut_words_check.py final-words.json --duration 58.4         after it: the finished file, transcribed again
    python3 scripts/cut_words_check.py final-words.json --duration 58.4 --kept kept-words.json
    python3 scripts/cut_words_check.py kept-words.json --allow "step by step" --max-open-wpm 280
    python3 scripts/cut_words_check.py raw-words.json --pieces pieces.json      before a render: does a cut land inside a word
    python3 scripts/cut_words_check.py --selftest

The words file is the transcriber's own shape: {"words": [{"text", "start", "end", "type"}]} in seconds (ElevenLabs
Scribe, or .claude/skills/shorts-editor/scripts/transcribe.py). Times are the cut's own times, not the raw tape's, for
the opening and ending checks; on a kept-words file still on the raw clock, pass --no-times. --pieces takes the cut list,
[[start, end], ...] or [{"a": start, "b": end}, ...] in the raw tape's seconds, with the raw tape's own words, and runs
only that check.

What it finds, and why each one exists (every one shipped or nearly shipped once):
  said twice            4 or more words repeated within the next 60 words: a double take left in the cut
  twice in a row        the same word or pair of words back to back ("category category")
  cut-off word          a word the transcriber ends with a dash: a false start or a half word at a cut
  opening too tight     the first word lands under 0.15 s into the file: the first syllable is lost on a phone
  opening too fast      the first 5 s run over 265 words a minute: viewers could not follow the first line
  ending clipped        the last word is under 0.06 s long, or the file stops within 0.12 s of it
  cut inside a word     with --pieces: a piece starts or ends in the middle of anybody's word
  missing words         with --kept: words you meant to keep that the finished file does not contain

It exits 1 when it finds anything, 0 when clean, 2 on bad input. A phrase repeated on purpose is passed with --allow.
It reads words, never sound: a clean result still needs a person to listen to the first 5 s and the last 3 s.
Standard library only, no key, no network. The numbers are measurements from one channel: start there, then set yours.
"""
import argparse, difflib, json, re, sys
from pathlib import Path

LEAD_MIN, OPEN_S, MAX_OPEN_WPM, LAST_WORD_MIN, TAIL_MIN = 0.15, 5.0, 265, 0.06, 0.12
RUN, NEAR = 4, 60


def norm(t):
    return re.sub(r"[^a-z0-9']", "", t.lower().replace("\u2019", "'"))


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    words = data["words"] if isinstance(data, dict) else data
    return [w for w in words if w.get("type", "word") == "word" and norm(w.get("text", ""))]


def repeats(words, allow=()):
    toks = [norm(w["text"]) for w in words]
    allowed = [" ".join(norm(x) for x in a.split()) for a in allow]

    def ok(phrase):
        return any(phrase in a or a in phrase for a in allowed)
    out, reported = [], -1
    for i in range(len(toks) - RUN + 1):
        if i <= reported:
            continue
        for j in range(i + RUN, min(i + NEAR, len(toks) - RUN + 1)):
            if toks[i:i + RUN] == toks[j:j + RUN]:
                n = RUN
                while j + n < len(toks) and i + n < j and toks[i + n] == toks[j + n]:
                    n += 1
                phrase = " ".join(toks[i:i + n])
                if not ok(phrase):
                    out.append(("said twice", words[i]["start"], f'"{phrase}", again at {words[j]["start"]:.2f} s'))
                reported = i + n - 1
                break
    for i in range(len(toks) - 1):
        if toks[i] == toks[i + 1] and words[i]["text"][-1] not in ".?!" and not ok(f"{toks[i]} {toks[i]}"):
            out.append(("twice in a row", words[i]["start"], f'"{words[i]["text"]} {words[i + 1]["text"]}"'))
        pair = toks[i:i + 2]
        if i + 3 < len(toks) and pair == toks[i + 2:i + 4] and pair[0] != pair[1] and not ok(" ".join(pair * 2)):
            out.append(("twice in a row", words[i]["start"], f'"{" ".join(w["text"] for w in words[i:i + 4])}"'))
    for w in words:
        if re.search(r"-{1,2}[.,]?$", w["text"]):
            out.append(("cut-off word", w["start"], f'"{w["text"]}"'))
    return out


def edges(words, duration=None, max_open_wpm=MAX_OPEN_WPM):
    out = []
    first, last = words[0], words[-1]
    if first["start"] < LEAD_MIN:
        out.append(("opening too tight", first["start"], f'"{first["text"]}" starts {first["start"]:.2f} s in; leave about 0.25 s of real footage'))
    end = first["start"] + OPEN_S
    n = sum(1 for w in words if w["end"] <= end)
    span = min(end, last["end"]) - first["start"]
    if span > 1 and n / span * 60 > max_open_wpm:
        out.append(("opening too fast", first["start"], f"{n / span * 60:.0f} words a minute in the first {span:.1f} s (ceiling {max_open_wpm})"))
    if last["end"] - last["start"] < LAST_WORD_MIN:
        out.append(("ending clipped", last["start"], f'"{last["text"]}" is {last["end"] - last["start"]:.2f} s long; end on the sentence before'))
    elif duration is not None and duration - last["end"] < TAIL_MIN:
        out.append(("ending clipped", last["start"], f'the file stops {duration - last["end"]:.2f} s after "{last["text"]}"'))
    return out


def split_words(words, pieces, tol=0.02):
    """Every piece edge that lands inside a word, whoever says it. tol: a word that starts exactly on the cut is fine."""
    out = []
    for n, p in enumerate(pieces, 1):
        a, b = (p["a"], p["b"]) if isinstance(p, dict) else (p[0], p[1])
        for w in words:
            if w["start"] < a < w["end"] - tol:
                out.append(("cut inside a word", a, f'piece {n} starts inside "{w["text"]}" ({w["start"]:.2f} to {w["end"]:.2f})'))
            if w["start"] + tol < b < w["end"]:
                out.append(("cut inside a word", b, f'piece {n} ends inside "{w["text"]}" ({w["start"]:.2f} to {w["end"]:.2f})'))
    return out


def missing(final, kept):
    a, b = [norm(w["text"]) for w in kept], [norm(w["text"]) for w in final]
    out = []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op in ("delete", "replace"):
            heard = " ".join(w["text"] for w in final[j0:j1]) or "nothing"
            out.append(("missing words", kept[i0]["start"], f'kept "{" ".join(w["text"] for w in kept[i0:i1])}", heard "{heard}"'))
    return out


def check(words, duration=None, kept=None, allow=(), max_open_wpm=MAX_OPEN_WPM, times=True):
    found = repeats(words, allow)
    if times:
        found += edges(words, duration, max_open_wpm)
    if kept:
        found += missing(words, kept)
    return sorted(found, key=lambda x: x[1])


def selftest():
    def ws(text, step=0.35, t0=0.3, dur=0.25):
        return [{"text": t, "start": round(t0 + i * step, 3), "end": round(t0 + i * step + dur, 3), "type": "word"} for i, t in enumerate(text.split())]
    clean = "I found a way to plan the week in ten minutes and this is how it works for me."
    cases = [
        ("a clean cut", check(ws(clean), 7.5), set()),
        ("a double take", check(ws("It takes care of everything for me. So it takes care of everything for me."), 6), {"said twice"}),
        ("the same, allowed", check(ws("It takes care of everything for me. So it takes care of everything for me."), 6, allow=["it takes care of everything for me"]), set()),
        ("a word twice", check(ws("This is category category four."), 3), {"twice in a row"}),
        ("a pair twice", check(ws("One more one more important thing."), 3), {"twice in a row"}),
        ("a repeat across a full stop is speech", check(ws("I said no. No means no here."), 4), set()),
        ("a half word", check(ws("I want to go- to show you."), 4), {"cut-off word"}),
        ("a tight opening", check(ws(clean, t0=0.03), 7.5), {"opening too tight"}),
        ("a fast opening", check(ws(clean + " " + clean, step=0.2, dur=0.15), 9), {"opening too fast", "said twice"}),
        ("a clipped last word", check(ws(clean)[:-1] + [dict(ws(clean)[-1], end=ws(clean)[-1]["start"] + 0.03)], 7.5), {"ending clipped"}),
        ("a file that stops on the word", check(ws(clean), ws(clean)[-1]["end"] + 0.02), {"ending clipped"}),
        ("a word lost in the render", check(ws(clean.replace("plan ", "")), 7.5, kept=ws(clean)), {"missing words"}),
        ("raw-tape times are not judged", check(ws(clean, t0=0.0), None, times=False), set()),
    ]
    raw = ws("it paid the bills for a year.")      # words start every 0.35 s from 0.3, each 0.25 long
    cases += [
        ("a piece that ends inside a word", split_words(raw, [[0.3, 1.1]]), {"cut inside a word"}),
        ("a piece that starts inside a word", split_words(raw, [{"a": 0.45, "b": 1.25}]), {"cut inside a word"}),
        ("edges between words, or exactly on one", split_words(raw, [[0.3, 1.27], [1.35, 1.6]]), set()),
    ]
    bad = 0
    for name, got, want in cases:
        kinds = {k for k, _, _ in got}
        if kinds != want:
            bad += 1
            print(f"FAIL {name}: got {sorted(kinds)}, wanted {sorted(want)}")
    print(f"cut_words_check selftest: {len(cases) - bad}/{len(cases)} cases pass")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", nargs="?")
    ap.add_argument("--duration", type=float, help="the finished file's length in seconds (ffprobe)")
    ap.add_argument("--kept", help="the words you meant to keep, to compare the finished file against")
    ap.add_argument("--pieces", help="the cut list, to find edges that land inside a word (runs only that check)")
    ap.add_argument("--allow", action="append", default=[], help="a phrase repeated on purpose (repeatable)")
    ap.add_argument("--max-open-wpm", type=int, default=MAX_OPEN_WPM)
    ap.add_argument("--no-times", action="store_true", help="the words are on the raw tape's clock: skip the opening and ending checks")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.words:
        ap.error("give a words file, or --selftest")
    try:
        words, kept = load(a.words), load(a.kept) if a.kept else None
        inside = split_words(words, json.loads(Path(a.pieces).read_text(encoding="utf-8"))) if a.pieces else None
    except (OSError, ValueError, KeyError, TypeError, IndexError) as ex:
        print(f"cut_words_check: cannot read the words: {ex}", file=sys.stderr)
        return 2
    if not words:
        print("cut_words_check: no words in the file", file=sys.stderr)
        return 2
    found = inside if a.pieces else check(words, a.duration, kept, a.allow, a.max_open_wpm, not a.no_times)
    for kind, t, what in found:
        print(f"{t:8.2f} s  {kind}: {what}")
    print(f"{len(words)} words, {len(found)} finding(s)" + ("" if found else "; now listen to the first 5 s and the last 3 s"))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
