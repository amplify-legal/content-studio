> **`content/taste/editing-checklist.md`** · written by you, in your own words, through the `taste-builder` skill (round 6), one line per thing that has gone wrong once · read by `cut-review` (runs it item by item), `long-form-editor`, `shorts-editor`.

# Editing checklist (the mechanical pass)

> One line per thing that has gone wrong at least once. A machine runs this item by item **before a person watches**, so review time goes to taste, not typos. It rules on nothing: it clears mechanics and hands the taste call to you. It applies on top of `editing-rules.md` and the piece's own brief.
>
> A checklist that starts at 5 real lines beats one that starts at 40 invented ones.

## Starting defaults, change them

1. **Minimal on-screen words.** Text carries keywords and structure, never sentences. If a card reads like a subtitle, cut words until it does not.
2. **Capitalisation is consistent.** One convention per video, held across every card, banner and title.
3. **Number formats match the audience.** Separators, currency and date order the way your viewers read them. Numerals as digits.
4. **Tutorials show where you are.** Numbered steps and progression markers, so a viewer scrubbing knows the shape.
5. **Every visual change is purposeful.** Motion for its own sake fails.
6. **Spoken options go on screen.** Whenever the speaker says "option A or option B" or "3 options", the options appear as a few words. Mechanical check: search the transcript for those phrases and confirm each has an on-screen counterpart.
7. **On-screen text for quoted audio is 2 or 3 word phrases**, never one-word flashes.
8. **No subscribe interruptions.** The ask lives on the end screen; the retention curve is the ask.
9. **Calls to action match the brief.** Count and placement as the brief says. A starting default: one call to action per video, placed between 30% and 40% of the runtime, never stacked. <Your rule on how many asks a video gets and where.>
10. **Every resource named out loud is shown on screen**, and every on-camera promise has a live link in the description (see `must-dos.md`).
11. **Every frame that will be posted is checked at full resolution** for faces of people who did not agree to appear, name labels, customer names, and private UI behind the work (sidebars, conversation titles, file paths).
12. **The best part is in the cut, and reached fast.**
13. **Every section boundary has a bridge.** A jump from one idea to the next with no spoken or shown transition fails, and so does a join where a removed section broke a count or a promise (see `editing-rules.md`).
14. **Sync is checked against the original tape**, never against the previous cut (both can carry the same fault).
15. **Nothing is said twice.** Read the kept words for double takes, a word repeated at a join, and half words (`scripts/cut_words_check.py`, installed at standard; it needs a word-timed transcript).
16. **No dead space at a cut.** Somebody is talking on both sides of every join; nobody looks at the camera in silence.
17. **On a long video, every piece of on-screen text sits in a box.** Loose text is a fix, with its timestamp.
18. **On a screen recording, the spot being named is highlighted** unless the speaker's own mouse is on it.
19. **Nothing sits still for over 20 seconds**, the last minute included. List each stretch.
20. **One clear question per short**, on the card and in the cut.
21. **Every name in the captions is spelled right**, read against a list of the people, companies and products on the tape.
22. **The first frame is clean**: nothing in shot that is not the subject.
23. **Nothing covers a face**, checked on every frame an overlay is up, not on 1 still.

## Mine

- [ ] <the thing, stated as a check, with the date it first went wrong>

## How the gate runs

- Input: the cut plus the piece's brief (`content/briefs/<date>-<slug>.md`, or the brief in the video's own folder).
- Output: a pass or fix list, item by item, with timestamps.
- The cut is also checked against the brief's vision section: what you said the best version looks like.

## Retro

A new line lands here the same session the fault is found, never after the next render. Date each addition.
