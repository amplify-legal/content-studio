# Edit lab: picture editing lessons (zooms, crops, framing, layouts, angles, light, cuts, encode)

> Part of the edit lab book, `content/reference/edit-lab/README.md` (built 29 Oct 2026 on the creator's ask: what we tried, what failed, how we got to the version that works). Each lesson: the final method, what was tried and dropped, how we got there, the starting default (the ruling it came from, said as a default you can change in your taste file), receipts, and where the rule also lives. A new lesson learned while editing is added here in the same session (README, "Keeping it alive").

Swept 29 Oct 2026 from the reference setup's build logs, taste files, runbooks, skills, script docstrings, review notes and work log. Receipts here are kept generic (a build log fix number, a measurement, a review date): the original files were private to that setup, and the measurements are the part that carries.

How to read "Where it lives":
- A path such as `content/reference/podcast-edit.md`, `content/taste/shorts-formats.md` or `.claude/skills/shorts-editor/` means the rule is also in a file of yours that a session loads or is pointed at (copied from this pack).
- `examples/podcast-shorts-pipeline/` means the rule lives in the reference shorts builder: its code (`pipeline.py`, `tutorial_look.py`) and its method notes (`README.md`, which hold the lessons of the build log).
- "This book only" means no other file carries it: in the reference setup it sat in a build folder, a research page, a script docstring or a work-log row that nothing told an editing session to read. Give it a home in your own taste files if you adopt it.

Names: guests are letters (guest X, guest G, ...), episodes are `podcast-guest-<letter>`, tutorials and live trainings are `tutorial-N`. "The host" and "the creator" are the same person (the channel owner), "the co-host" is a second creator with her own channel, "the editor" is the person who cuts most episodes.

---

### 1. Shot grammar of a podcast episode (punch-in levels, singles, the wide)

- **Final method:** On one-camera two-shot tape: the wide is a 1.35x punch-in as the base, the host's single 2.5x head and shoulders, the guest's single 2x chest up; once legs are down the wide dominates and singles are sprinkled by feel. Guest X's crops as built: wide `crop=1422:800:249:20`, guest `crop=960:540:30:290`, host `crop=768:432:950:200`, card `crop=768:432:292:250`; the pixel offsets are that tape's, the zoom policy carries. On multi-track Riverside tapes the shot grammar became cards per person (see lesson 2).
- **Tried and dropped:** A symmetric punch-in on the wide to hide the legs: all 3 zoom levels were rejected on the reference frame, because with crossed legs the knees sit centre frame, so any punch-in makes legs bigger (29 Aug). Singles used instead of the zoom: rejected in favour of singles on top of the zoom (same day).
- **How we got there:** The creator's note on guest X's teaser v1 about legs in frame, 2 punch-in reframe options built, shown as stills, then the ruling.
- **Starting default (the creator's ruling, 29 Aug):** singles on top of the zoom, never instead of it: 1.35x for the frontal wide, 2.5x for the host's single, 2x for the guest's; once legs are down, mainly the wide, with singles sprinkled through. Change the numbers in your taste file; the reason (knees grow with any punch on a crossed-leg wide) holds.
- **Receipts:** the creator's review of guest X's teaser v1, 29 Aug; the episode build's crop table.
- **Where it lives:** `content/reference/podcast-edit.md`, `content/reference/podcast-edit-runbook.md`.

### 2. The frame follows the people (layout per stretch on a 3-track podcast)

- **Final method:** Per stretch, 1 card (the speaker alone), 2 cards, or all 3, with the house layout (layout B on podcast-guest-g) as the default the cut returns to. A person who reads bad (eyes down, dark, off camera, unengaged) comes out of the frame; the speaker is never dropped. Built by a `choose_layouts.py` step (copied episode to episode), with a reason per stretch written by a `frame_reasons.py` step to `build/frame-plan-reasons.json` (podcast-guest-u, 27 Oct). Anyone named, introduced or addressed is on screen in that sentence; consecutive trailer moments never share speaker and frame.
- **Tried and dropped:** A fixed grid for the whole episode (guest G's trailers T1 to T3 kept the co-host in her card looking down through a key clip and the host's card underexposed; 6 Oct). 3 equal boxes on a live workshop: it did not work (16 Sep). The machine choosing all 29 stretches of podcast-guest-g itself and calling them locked, which the creator called a major failure (13 Oct). Guest Q's trailer with 3 moments in 1 frame, read as 1 long clip, and the host full screen while naming the co-host off screen (22 Oct).
- **How we got there:** Guest G's trailers (the 6 Oct ruling), guest G's run 4 adversarial check (eyes-down stretches of up to 20 s left on screen), guest Q's cut (22 Oct), guest U's cut (27 Oct, reasons file added; "the co-host named off screen at tape 796.60, now on B" fixed by an independent cut-review).
- **Starting default (the creator, 6 Oct and 22 Oct):** you do not have to fit everyone in every frame. If somebody does not look good, change the frame to show the others, or only the person speaking; 1, 2 or 3 on screen are all fine. Keep asking: what is the viewer watching at this moment, what should they take out of this section, and is that being achieved?
- **Receipts:** the creator's reviews of 6 Oct and 22 Oct; the guest U episode's state file ("Frame" paragraph).
- **Where it lives:** `content/reference/podcast-edit.md` (the frame follows the people). The reasons-file step (`frame_reasons.py`): this book only.

### 3. How often the frame changes (monologue rotation, no slivers, never mid-word)

- **Final method:** In 1-person stretches the frame changes every 10 to 20 s at the speaker's pauses; back and forth stays as is. Every turn over 24 s is cut at pauses into 10 to 20 s chunks rotating through the speaker alone, 3 equal cards, 2 cards and B (`rotate_monologues`). No frame under a second: a sliver under 5 s folds into a neighbour. A switch moves to the nearest gap of 0.12 s or more within 1.5 s; an override edge snaps to a turn end within 2.5 s. A talker must hold a turn of 1.2 s or more to be put on screen. Shorts from podcasts: any hold longer than 8 s is split at silences with the punch alternating 1.0 / 1.12 / 1.0 (a `split_long` step in the podcast shorts build).
- **Tried and dropped:** The first rotation run left a 0.9 s flash at 797.5 to 798.4 (20 Oct); 3 switches mid-word in crosstalk found by the second independent review pass (20 Oct); guest U's v1 had a 1.67 s flash at the T3 join and a 0.92 s flash where a cut resumed, both folded (27 Oct).
- **How we got there:** Guest G's build, then carried into podcast-edit.md on 20 Oct.
- **Starting default (the creator, 19 Oct):** "This is not a Mr. Beast video." No switch every 2 seconds; in the less interactive stretches where 1 person speaks, a frame change every 10 to 20 seconds helps retention.
- **Receipts:** the creator's review, 19 Oct; the episode build's rotation step.
- **Where it lives:** `content/reference/podcast-edit.md` for podcasts. The 8 s / 1.12x punch alternation on podcast shorts: this book only.

### 4. Face reading for layouts (who looks bad, automatically)

- **Final method:** A 1 fps scan per track at 640x360 inside the on-screen crop: OpenCV Haar frontal face, Haar eyes, face-box luma (`scan_faces.py`). A second reads bad on no face, a face under 70 percent of that person's median brightness, or no eyes where that person's eyes are usually found; a 5 s window is "b" when 3 or more of its 5 seconds read bad (`prep_faces.py`). A listener is dropped from a turn when at least half the samples inside it read bad (`choose_layouts.py`).
- **Tried and dropped:** Hand-marked labels every 5 s from contact sheets on podcast-guest-g (worked but slow); a 20 s visual read on podcast-guest-q; the Haar eye count used alone misses eyes on a small, low face: eyes found in 58 percent of the co-host's seconds against 81 percent on guest Q's (written 20 Oct). Run 4 policed eyes-down at a grain coarser than the fault, so 5 stretches of up to 20 s stayed (13 Oct).
- **How we got there:** Guest G (by hand), guest Q (a sub-agent read plus the scan), guest U (the options-build scan re-indexed to the master clock).
- **Starting default:** the "frame follows the people" default above; no separate ruling on the method.
- **Receipts:** the docstrings of `scan_faces.py`, `face_labels.py`, `prep_faces.py` and `choose_layouts.py` in the guest U episode build.
- **Where it lives:** `content/reference/podcast-edit.md` names the automatic read (since 29 Oct; before that it said listeners were marked by hand, which was out of date against the code). The thresholds (70 percent luma, 3 of 5 seconds, the eye count never alone): this book.

### 5. A second camera angle from one camera (real-pixel punch-in vs generated)

- **Final method:** The real-pixel 1.5x locked-off punch-in is the default cutaway (sync 0.985 on the lip meter). Cut between master and close-up on a sentence or breath, hold 3 to 8 s, tight on the line that lands; 1 slow push per point, never 2 in a row; never past 1.5x on a 720p track; no close-up while he leans up. Line the angle up by its audio, not its first frame. Omni only as a test: real audio in, no reference image, shift the audio 10 to 45 ms, expect 24 fps, check every frame for where the angle holds.
- **Tried and dropped:**
  - 26 Aug: deep research (5 agents), verdict "not ready, punch-in and second camera win".
  - 10 Oct: Omni Flash 35 degrees (mouth 90 to 100 ms early, sync 0.40 after 6 s), Omni 1.1 35 degrees (expression changed at 6.14 s, hands dropped, a plant deleted, 60 ms early, 24 fps), Omni wide (hands gone, an invented mic and desk), refined R1 (a hidden cut at 0.58 s), R2 20 degrees (sync 0.77). A 2.5D slider was "usable with limits" (halo on fast moves). The first A and B real-pixel files were 1 frame (33 ms) early, fixed to 0 ms.
  - 28 Oct: 11 Omni 1.1 runs on tutorial-2's camera track, 7.47 USD: a reference image hurt sync (0.30, 0.64); 0.8x slowed input gave true 30 fps but lost the locked camera; 5 of 11 angles drifted or snapped back; hands always dropped, ghosted or invented; the room always redrawn. 1 candidate, clip A at 20 degrees, sync 0.937 on a 3.3 s window.
  - The co-host, 22 Sep: a real second angle from a phone was proposed ("4K vertical on a tripod 30 degrees off axis, Tella audio as master, clap sync"); no record found that it was shot.
- **How we got there:** The creator's 26 Aug seed, his 8 Sep ruling naming side-angle AI camera generation as a thing to explore, the 10 Oct lab, then the 28 Oct v2 on his word.
- **Starting default (the creator, 8 Sep, 10 Oct and 28 Oct):** explore side-angle generation and any video AI opportunity; on 28 Oct "figure it out", with Gemini or Omni expected to do the job; and the standing rule: a generated camera angle that drifts identity or lip sync is a fail. Open: the creator's watch of the 28 Oct test page.
- **Receipts:** the 10 Oct virtual-angles lab (verdict table); the 28 Oct v2 test page; the build notes of 10 Oct and 28 Oct.
- **Where it lives:** `content/reference/media-gen.md` for the Omni findings and the punch-in default. `content/reference/podcast-edit-runbook.md` points to the 28 Oct test (since 29 Oct; it had called a generated side angle unproven, stale against media-gen). The cutting recipe (sentence or breath, hold 3 to 8 s, 1 push per point, never past 1.5x at 720p, align by audio): this book only.

### 6. Source resolution: why punch-ins had no pixels (Riverside 4K, Tella camera 720p)

- **Final method:** Riverside Studio settings > Recording > Video set to Advanced, Up to 4K HD (since 28 Oct). A track still at 720p after that means the camera feed. The Tella camera track is also 1280x720 even when its composite exports 3840x2160; Tella's Mac prefs already read `cameraQualityLevel = ultra`, so the suspect is the iPhone used as Continuity Camera, untested at what it hands the browser. Next check: a 10-second Tella and Riverside test take, ffprobe the camera track.
- **Tried and dropped:** Every podcast track since August came down 1280x720 (5 episodes, the last on 26 Oct); the 10 Oct lab found no 1080p camera track of the host alone anywhere. Blaming Tella's setting: ruled out 28 Oct.
- **How we got there:** The angle work kept hitting the 720p ceiling.
- **Starting default (the creator, 28 Oct, "you do it"):** the machine switched the Riverside quality itself. Record at the highest quality the studio offers, and check the camera track, never only the composite.
- **Receipts:** build notes of 28 Oct (the switch, then the Tella setting ruled out).
- **Where it lives:** `content/reference/podcast-edit-runbook.md` (Riverside). The Tella-camera-is-720p finding and the iPhone hypothesis: this book only.

### 7. Upscale ceilings (how far a tile or a webcam can be blown up)

- **Final method:** Judge at 1:1 pixels, never preview size. A 384x216 Zoom tile upscales cleanly to 2x, acceptably to 2.5x, mushily at 3x. Going vertical crops the width, so the factor is set by source height: a Zoom gallery tile 480x270 needs 4.43x for a 1080x1206 slot (mush), a share-strip tile 8.93x (gone). A higher-bitrate master does not add pixels. Where only a tiny tile exists, show it as a "medallion": cut the source box, scale 2.5x (610x340), a 6 px border in the brand accent (`{BRAND_ACCENT}`), centred at the panel top, the tile itself stretched, blurred (40) and darkened below so captions stay readable. A webcam bubble upscale with "lanczos plus light unsharp, 2.5x was fine on a phone at 318 px source".
- **Tried and dropped:** A landscape 540 px inset in a vertical frame, approved then superseded the same day by the creator's format ruling (29 Aug, lesson 8). Blowing a 244x136 Zoom tile to the panel width (4.4x) on tutorial-3's shorts (27 Oct, build log fix 50). The medallion on the look's light ground put white captions on paper, unreadable (fix 58).
- **How we got there:** A conference session's shorts (29 Aug), tutorial-3 as a workshop (Sep), tutorial-4 short B (5 Oct), tutorial-3's training shorts (27 Oct).
- **Starting default (the creator, 27 Oct):** for a tiny tile, upscale it 2.5x into the face medallion, never to the panel width (his pick for tutorial-3's 3 shorts).
- **Receipts:** build log fixes 50 and 58; the upscale ceiling measurements above.
- **Where it lives:** `content/reference/workshop-edit.md`, `content/frameworks/short.md` and `content/taste/shorts-formats.md` for the ceilings and the cost table. The medallion method (2.5x, border, darkened stretched tile under it): `examples/podcast-shorts-pipeline/` (`pipeline.py`, README).

### 8. Reframing to 9:16 (crop, never letterbox; zoom on wide tapes; face high)

- **Final method:** Crop the source to the format; never letterbox a landscape onto a blurred copy of itself. On wide two-hander tapes zoom (about 405x720 source px, 2.67x, eyes near 40 percent) with a manual `crop` per speaker shot, because the Haar detector mistakes other things for faces on that shot. Wave1 auto framing: the face (Haar width) fills about 30 percent of the 1080 width, never past `max_upscale` 2.8, eyes at 40 percent of the crop height (the wave1 shorts builder). The mouth and chin never enter the bottom band (below y 1500) at any second, framed from the whole cut's lowest mouth; the freed bottom is filled with a faded or blurred extension of the same video, never a black bar. Faces and words inside the middle 92 percent of width. Shorts-editor skill for a landscape 4K raw: `crop=1215:2160:<x>:0,scale=1080:1920`, libx264 crf 18; check rotation metadata first (a "1920x1080" phone clip can be portrait).
- **Tried and dropped:** A full-height 9:16 crop of guest X's outdoor camera: face small at the top, captions on the knees (25 Sep). A landscape dropped into vertical (wave1 pick 5, 3 Oct: the creator was too small in the frame). A board-over-voice full-bleed crop without his face (tutorial-4 short B, 28 Sep, rejected 5 Oct: "not really a short, just a crop of a recording"). A safe-area check on the retired y 1680 line passed a covered mouth (a client consult short v2, 23 Sep).
- **How we got there:** A conference session's shorts (29 Aug), the safe frame measured on a 5.4 inch phone (16 Sep), the consult short (23 Sep), the wave1 builder (25 Sep), the wave1 picks (3 Oct), tutorial-4 (5 Oct).
- **Starting default (the creator, 29 Aug and 23 Sep):** adapt to the format; putting a landscape into vertical just to fit a short is not the approach (the short-form teaching he follows). Keep the face high: bump things up and let a faded part of the video fill the bottom.
- **Receipts:** the creator's reviews of 29 Aug, 23 Sep, 3 Oct and 5 Oct.
- **Where it lives:** `content/frameworks/short.md`, `content/taste/shorts-formats.md`, `.claude/skills/shorts-editor/SKILL.md`.

### 9. Face crop geometry in the shorts pipeline (crown, chin, hard edges, pillars)

- **Final method (the editor's podcast-shorts pipeline, 27 to 28 Oct):** the crown is estimated as the Haar box top minus 0.55 of the box height (0.45 cut hair); the face cache records the highest brow seen, not the median; the crop grows 8 percent a step (up to 1.6x the region's height, faded extension below) until crown and chin fit; `crop_hard: true` on a webcam bubble so the crop never rises above the bubble and shows the board; a bubble narrower than the panel's aspect is pillared rather than blown to 85 percent of the panel; a two-shot person's crop hint grows sideways away from frame centre; a webcam bubble face (100 to 150 px) is never found by Haar on a 1920 frame (230 px minimum), so `people.host.crop` is measured by hand on 1 frame; on composed Riverside "magic" files whose layout switches inside a piece, `people.<role>.layouts` per time range; hand boxes follow the Haar convention (brow to mouth, square). Burned name tags and family photos are cropped out in the spec. **The grow-and-clamp placement above was replaced on 27 Oct by the panel solver (lesson 32); the crown estimate, the highest brow, `crop_hard`, the hand bubble crops and `layouts` carry over.**
- **Tried and dropped (all 27 and 28 Oct, the build log):** the lowest chin sampled from 10 frames at 3 points (lean-ins landed 2 to 106 px into the band, fix 4); the crown at 0.45 of the box (hair on the seam, fixes 23 and 34); the crop capped at 1.45x (chin fails, fixes 36 and 48); the crop free to rise above a bubble (the board and the whiteboard's zoom bar showed, fixes 47 and 49); Haar on a split tile took an eye for a face (154 px box, crown cut, fix 54); hand boxes drawn brow to beard failed the bounds (the build log's hand-box note).
- **How we got there:** 3 night passes of the editor's shorts conductor, each fix read at full resolution.
- **Starting default (the host and the editor, round 3, 28 Oct):** never cut half a face off; the face box should usually span the panel from left to right.
- **Receipts:** build log fixes 4, 23, 34, 36, 47, 48, 49 and 54, and the hand-box note; an earlier per-clip face lesson in the shorts-editor skill (a workshop tape, 21 Aug: 1 global crop was 50 to 100 px off per clip; the mic-darkness centroid and skin-tone detectors "both lied confidently").
- **Where it lives:** `content/taste/shorts-formats.md` for the goal (face box full width) and `.claude/skills/shorts-editor/SKILL.md` for "measure the face centre per clip". Every geometry number above: `examples/podcast-shorts-pipeline/` (`pipeline.py`, README).

### 10. Faces bigger, blur low (round 2 and round 3 shorts defaults)

- **Final method:** Faces about 50 percent bigger, the office cropped off the sides; blur only on the bottom of the frame (the code moved it to the bottom 15 percent, `BLUR_TOP 1640`, fix 171); no blur with several people; nothing placed on a face (the title leaves at about 28 s, lists stack from y 238 above the head); the face box full width with chin, neck and collar inside (`collar_max`, fix 172).
- **Tried and dropped:** Blur from the bottom 20 percent (`BLUR_TOP 1536`) was still too high (guest O's style D, 28 Oct, fix 171). "Faces about 50 % bigger" was NOT done in the afternoon handover because it collides with the face bounds (chin at or above 1260, captions 1190 to 1500) and needed the layout reset (the build log); builder A did that reset the same night (fix 83): `face_px` per panel about 1.5x round 1, taken as close as the rules allow, and on the drawn answer panels `face_high_ok` now reads what the 1260 chin stood for, the mouth above the caption block (1240), chin to 1340. Measured: guest O under the card about 460 px against 175; guest C's M2 hook guest 141 to 223 px (1.58x). A pillar fallback blurring the whole panel. Guest Q's F1 still had the co-host's face small in the question hook on 28 Oct.
- **How we got there:** The review sets of 27 and 28 Oct.
- **Starting default (the host and the editor, 27 and 28 Oct):** faces about 50 percent bigger (crop the office off the sides), blur only the bottom 20 percent; then "blur stays low on the frame". The code went to 15 percent because 20 was still too high.
- **Receipts:** build log fixes 83, 171 and 172; the review sets of 27 and 28 Oct.
- **Where it lives:** `content/taste/shorts-formats.md` and `content/taste/shorts-profiles.md` ("Across every profile") for the rulings. The 15 percent number and the "50 percent bigger collides with the caption block" constraint: `examples/podcast-shorts-pipeline/`. Conflict to settle in your taste file: the ruling said 20 percent, the code says 15.

### 11. Reframe pops inside continuous takes (1 framing per piece)

- **Final method:** A reframe lands only on a tape join where the picture itself jumps. Inside a piece: 1 zoom for the whole piece (the smallest any of its shots needed) and 1 x0 from the median face centre; shots merge into holds; where a lean-in forces a move, the window follows the chin as 1 slow move (a running max over plus or minus M_EASE frames, then a Gaussian), never a step. (A consult short's v4 framing script, `frame_v4.py`.)
- **Tried and dropped:** v3 framed every "shot" between silence trims, so the zoom popped 6 times inside continuous takes at 1.44, 9.84, 11.96, 21.44, 23.48 and 34.12 s (cut-review 3, 23 Sep). A 0.8 s eased drift between holds lifted him into the card area before the lean-in (24 Sep). A step only to 340 still let his face drop 76 px (24 Sep). A still join at 18.52 popped (cut-review 4, fix D).
- **How we got there:** A client consult short, v3 to v4, 2 independent cut-reviews.
- **Starting default:** none from the creator on the method; it came from cut-review. Use 1 framing per continuous piece.
- **Receipts:** the v4 framing script's docstring; cut-reviews 3 and 4 (23 and 24 Sep).
- **Where it lives:** this book only. Related: "A shot change is a join, the same as a cut" (captions only, `content/taste/shorts-formats.md`).

### 12. Push-ins and zoompan (stills, frame duplication, continuous pieces)

- **Final method:** A still holds still: never a slow push-in on a card or a photo; test with `tblend=all_mode=difference,signalstats`, YMAX should sit at 0 to 2. On footage, a punch is a hard cut to a tighter crop around the same centre (eyes kept high), not an animated zoom. Where a push-in on a screen insert is used (the co-host's long form A), each insert is 1 continuous piece so the push never restarts, and the push is capped at 4 percent (v9).
- **Tried and dropped:** A `zoompan` push-in on guest O's card in a conference cut: "a weird static or flicker", median 11 levels of per-frame change, spikes to 223 (11 Sep). `zoompan` on guest X's shorts: it duplicated frames 18x on this source, and crop/scale expressions cannot animate size, so the punch is a cut (4 Sep). Long form A v2 split screen inserts at pauses, and the zoom jumped (7 Oct). Long form A's push-in `min(1+0.00035*on,1.10)` (up to 10 percent), capped at 4 percent after the cut-review of v8 (16 Oct).
- **How we got there:** The conference cut (the creator's flicker note), guest X's shorts round 2, the co-host's long form A v2 and v9.
- **Starting default (the creator, 11 Sep):** a still holds still; he asked for the screen with the guest's picture to be made static.
- **Receipts:** the flicker measurement (median 11, spikes to 223, 11 Sep); the zoompan duplication finding (4 Sep); long form A's cut-review of v8 (16 Oct).
- **Where it lives:** `content/reference/workshop-edit.md` ("a still holds still"). The 18x duplication ban, punch-as-cut, the continuous-piece push and the 4 percent cap: this book only. Conflict to settle: the co-host's long form A put a push-in on clean-screen stills, which workshop-edit.md forbids; no ruling reconciles them.

### 13. Movement on a static clip (slow push, auto-zoom punch, fake handheld)

- **Final method (recommended, not yet ruled):** keyframe the move in the shorts builder (ffmpeg or HyperFrames, $0, audio bit-identical); never a video-in/video-out model for the movement pass. Measured norms: slow push-in 1.11x to 1.44x over 4 to 7 s, linear, centred; auto-zoom punch 2.0x to 2.9x in 0.5 to 0.9 s, eased (S-curve or ease-out), release about 0.8 s; fake handheld about 1 percent of width drift per frame, 0.3 degrees roll, and a quarter of that the ceiling to test on screen text. Captions never move with the picture: screen zooms run on the screen layer before captions are composited (route G cropped the title and lost captions on the finished file). Gemini 3.8 Flash as a reader of where moves belong worked ($0.02, every move on a word boundary) but its pixel anchors were off by about half; an anchor must protect the title as well as the captions (1.18x punches cut the title's top line).
- **Tried and dropped:** An Omni edit on the finished short, 27 Oct: asked 108 percent, zoomed to about 142 percent, cropped the title, redrew and retimed captions with 1 line invented, 24 fps, audio re-synthesised ($1.64); asked 104 percent with "do not redraw text", no zoom at all. Omni on a text-free face band (28 Oct) kept the face, about 1.08x, but changes frame size, frame rate and audio timing, so it is not a drop-in layer. Seedance and Veo untested (the provider balance was empty).
- **How we got there:** The creator's 27 Oct ask, 12 YouTube examples measured frame by frame, 2 rounds, an independent verifier (12 findings applied).
- **Starting default:** none yet. The ask (the creator, 27 Oct): styles he had seen, likely on TikTok, that give a static video some movement that does not feel shaky but feels captivating. No pick yet.
- **Receipts:** the 27 Oct movement research page, with its teardown and its measurements of the 12 examples; build notes of 27 and 28 Oct.
- **Where it lives:** this book only. Nothing in taste.

### 14. Zooms on screen recordings and screen shares

- **Final method:** Every prompt the creator reads on screen: zoom in extending from the box's top-left edge, a yellow highlight on the words as he reads them, 1.2x speed, no caption strip of the prompt text. He highlights with the native mouse while recording so the zoom-and-highlight pass is not hand work. In podcasts, zoom into what is on a screen share so it reads. In shorts, the screen capture is big (the window fills the width, words readable at phone size). Tella route (untested through the MCP): `generate_auto_zooms` from his clicks, a few changes a minute at most, the camera never covers text, a cursor or a result.
- **Tried and dropped:** A caption strip of the prompt text, which the creator had asked for minutes before, replaced by the editor's highlight (14 Oct review call). An overnight highlighter job was never used on the masterclass cut; its export never landed and the editor did it by hand (15 Oct). On 1 chart: "We can't even zoom in that much. Just let it go." (15 Oct).
- **How we got there:** The tutorial-5 and tutorial-2 (masterclass) review calls with the editor (Sep to Oct).
- **Starting default (the creator, 14 Oct; the editor, 10 Sep and 16 Oct):** zoom in properly, then highlight in yellow; about 1.2x speed is good. The editor's ask: remind the creator to highlight while recording, every time something is recorded. The editor: zoom into what a podcast guest shares on screen.
- **Receipts:** the review calls of 10 Sep, 14 Oct, 15 Oct and 16 Oct.
- **Where it lives:** `content/taste/kinds/masterclass.md` (quotes from the calls, not a rule) and `content/taste/shorts-formats.md` (the shorts screen-capture rule); the Tella zoom plan is untested. The method (top-left origin, yellow highlight, 1.2x, no prompt caption, mouse highlight on the record, podcast share zoom): this book only. Note: `content/reference/podcast-edit.md` has no screen-share zoom rule; its screen-share rule is the privacy one.

### 15. Screen plus face layouts for tutorials and masterclasses

- **Final method:** When the creator talks over the screen, the screen plays full frame with his face in a corner; his face alone only for stakes and judgment lines; seconds of screen talk shown face-only near 0. His face never covers the prompt: the face window moves or zooms. Where the face would cover text, switch to his full face to deliver the key-lesson line. Full screen on him when he leaves the resource. The editor's 2 jobs on a masterclass: layouts, then cuts. Present visible layout and timing options before rebuilding.
- **Tried and dropped:** An outside AI "director" pass (a ChatGPT/Codex conversation) on tutorial-2, cut V5: his face alone 912 s, screen alone 339 s, 0 units with both, 546 s of screen talk (46 percent) shown as his face. Rejected 9 Oct: there was plenty of material from the screen share and from his face, and it has to be combined the way the other videos do it and the way Tella can.
- **How we got there:** The 22 Sep, 7 Oct and 9 Oct review calls; the 10 Oct review of the director conversations.
- **Starting default (the creator, 7 Oct and 9 Oct):** the face never covers the prompt (move the face or zoom); go from the screen share to the full face to deliver the line, even if it takes a cut; focus on the layouts, then the cuts.
- **Receipts:** the review calls of 7 Oct and 9 Oct; the 9 Oct rejection note.
- **Where it lives:** `content/taste/cut-feedback/` (keep your own rejection notes there) for the rejection and "present layout options"; `content/reference/workshop-edit.md` for the deck version (deck full frame, presenter picture-in-picture). The positive layout rules (screen full frame plus corner face, the face never covers the prompt, full face for the key line): this book only; `content/taste/kinds/tutorial.md` and `masterclass.md` point to editing-rules without them.

### 16. Picture-in-picture, camera box and split view (from the co-host's channel, her long forms)

- **Final method:** Place the camera box per screen with a `pip_place.py` step against the union of every state's boxes (Tella's box measured on each recording: 527x513 bottom-right, no margin, 7 Sep). Where no corner is free, the split view: screen left at 1300 wide, the camera cropped tall in a white-edged panel right. The split view redrawn so titles do not land at 60 percent. On a Tella screen-share export, her camera bubble (1485,617 400x226) cut out and shown 2.15x above the slide.
- **Tried and dropped:** The camera box covering a dashboard tile (266 px free either side, too narrow, 7 Oct). A split view scaling the whole 1920 slide into the left 1200 px: the text was really small compared to the bubble (the co-host, 14 Sep).
- **How we got there:** The co-host's long form B v16 to v19 (Sep), long form A v1 to v21 (Oct).
- **Starting default (the co-host, 14 Sep and 7 Oct):** slide text never small next to the bubble; make the bubble video of her face bigger.
- **Receipts:** the co-host's reviews of 14 Sep and 7 Oct; her channel's shorts editor spec.
- **Where it lives:** the co-host's own project notes only. Nothing in `content/taste/`.

### 17. Zoom-tape and Live layouts (workshops, LinkedIn Lives)

- **Final method:** Crop below the browser bar, deck full frame, presenter picture-in-picture; the PIP follows the voice (Scribe diarization verified against the active-speaker tile); measure the share seam every 10 s and take the narrowest (it moved 1669 to 1621 px mid-tape); layout hand-offs measured to the frame by frame difference; LinkedIn Live layout switches animate about 1.3 s, so freeze on the last clean frame 3 frames before; a stream's layout switch is a 0.4 to 0.6 s crossfade measured at 60 fps; a slide-led short pins the slide for the point. Tutorial-6, a 3-person LinkedIn Live (21 Oct): trio tiles in the look the creator picked from a large business-education channel, the deck layout 40 s after each slide change, solo frames in 24 s plus the 1-person stretches.
- **Tried and dropped:** The PIP hard-wired to the host for 3m32s with 48 s of a co-presenter teaching (16 Sep); a half-second hand-off let 10 frames of unblurred attendees through (645.5 vs 645.88); a seam crop fixed at the first measurement leaked 48 px of attendees; equal boxes for a silent co-host (16 Sep); half-second sampling put the wrong build on screen at 28 slide changes (25 Sep).
- **Starting default (the creator, 16 Sep):** 3 people in same-sized boxes does not work: it takes space and attention away from the main act of the start, the host. Use the space on the screen: the title bigger, both frames bigger.
- **Receipts:** the creator's 16 Sep review of tutorial-1; build notes of 25 Sep and 21 Oct.
- **Where it lives:** `content/reference/workshop-edit.md`. The tutorial-6 recipe (the 40 s deck rule, the trio look): this book only.

### 18. Tutorial shorts layouts A, B, C

- **Final method (29 Oct, builder T, `tutorial_look.py` and `tutorial.html` in `examples/podcast-shorts-pipeline/`):** A and C are solved per short by `fit_layout` from the creator's face measured with cv2 (Haar median of 7 frames, no ffmpeg): the head at least 450 px hair to chin and full width where the webcam allows (`HEAD_MIN`, k = max(1080/width, 450/span)), the chin estimate at 1352, the face panel from no higher than 884 (`FACE_TOP_MIN`) to 1920, captions 1 line in a dark box at 1400 to 1496 under the chin, the screen card 1040 x 508 (y 364 to 872) under a 2-line title at 58 px. A webcam narrower than the crop gets soft pillars (its edge columns stretched and blurred) and its foot and headroom stretched and blurred (`fill_outside`), so no paper is left. C's screen is its own band under the title, edge to edge, 90 px side fades (A's 40), the card's top and bottom faded 26 px. A region may carry `block` (the text block a clause sits in) so the view shows the lines from their first word at the read floor (9 px capitals at 375 wide times `BLOCK_OVER` 1.12, about 10 px) and pans as he reads. A sidecar may name a face per speaker (`"faces": {role: {file, face_region}}`), so a 3-person Live shows each piece's own speaker (fix 163). B: the face full width on top, the screen strip 1040 x 420 (y 962 to 1382), captions in a dark box (ASS BorderStyle 3, 75 percent black, 10 px padding), its card in the title's seam while the title dips out. The title exits at 28 s; the credit takes its box. The creator's pick was "Mix, by moment"; the builder then picked per short (tutorial-7 C, tutorial-5 A, tutorial-8 B; fix 74 and the tutorial look notes, item 4), and the round-1 checker moved tutorial-7 to A because C's circle hid the buttons (fix 147). Proven: tutorial-7's F1 in layout A passed round 3.
- **Tried and dropped:**
  - 27 Oct: C's face a 290 px corner circle ("never small in a corner", replaced by a 640 px circle, fix 107); B's crown under the platform chrome (fix 151); a credit pill mid-frame over a card (fix 145).
  - 28 Oct: A's face a 720 px inset with a 966 card; B white captions on paper in an 866x222 strip; C a dark circle with the screen behind the face. Podcast style on tutorial shorts (27 Oct): the creator said it was just not going to work.
  - 29 Oct, fixed bands (face 874 to 1514, a 1.69:1 panel): a 330 px square webcam could fill it only by cropping 195 of its 330 rows, so the caption sat on his chin and the card edge cut his crown, with 406 px of paper under the face (build log T:210). Then the head first at 600 px left the screen 360 px tall and unreadable (T:220). Then a screen card of 640 with the head fitted to 1036 to 1386: the head about 285 to 320 px, small, and the caption box 5 to 12 px under the chin (tutorial-7 layout C round 3, T:229).
- **Trade, named:** the screen card is 508 tall, under the 600 to 700 asked for that afternoon, because the head needs 450 px (T:230). Open on the renders: tutorial-5's square webcam gives k 1.91 with pillars; the 'ignore all of this' wash reads as a text selection, not an instruction (tutorial-7 layout C round 3, taste note 3); tutorial-8's layout B leaves 420 px of empty paper at the foot, and its boxed captions draw a box per word whose overlaps make a darker stripe between words (an earlier round-3 verdict on tutorial-8's M1, taste notes 2 and 3); tutorial-6 M2's second speaker has his crown cut in the source itself (the build log).
- **Screens on the operator look (podcast pipeline):** a `screen.file` with a measured crop is still composited from the mkv's 0 s, never seeked to `screen.pieces` (open in the build log); a screen with no file, no crop or an unmeasured crop is not composited and the window draws the spec's steps instead, `screen.draw_steps: true` (fixes 26, 43 and 52).
- **Starting default (the creator, 27 and 28 Oct):** podcast style does not carry to tutorial shorts; the tutorial profile is mixed by moment (A screen hero, B split, C full-bleed); and on look H, "the best short so far ... straight VALUE".
- **Receipts:** build log fixes 100 to 166 and 178 to 180, T:210 to T:231; the 5 tutorial round-3 verdicts.
- **Where it lives:** `content/taste/shorts-formats.md` for the rulings. The pixel layouts and the "mixed by moment" pick: `examples/podcast-shorts-pipeline/` (`tutorial_look.py`, `tutorial.html`, README).

### 19. Light matching and colour grading (LUTs, cubes)

- **Final method:** A light-match tool on the assembled cut, before captions and graphics (ours is `footage_light_eq.py`, run as `apply CUT.mp4 OUT.mp4 --report R.json --cube-dir CUBES/`; it is not shipped in this pack, and the method below is enough to rebuild it). Per shot: white balance from the room's near-grey pixels at 60 percent, then a pull of 85 percent toward 1 shared skin colour (R/G and B/G in linear light), exposure putting the face at L* 57, shadows to 1 black level (L* 4), a soft shoulder, smoothed over about 1 s inside a shot and never across a cut; it writes a `.cube` per shot for Premiere (Lumetri, Basic Correction, Input LUT) or Resolve (untested inside Premiere). On multi-camera podcasts (guest S's options build) 1 fixed correction per camera, measured on 6 samples of 5 s, its `.cube` applied to every segment of that camera (a `prep_light` step). The co-host's Live shorts: `eq=gamma=1.4:brightness=0.03:contrast=1.06:saturation=1.08`. Guest X's episode: `unsharp=5:5:0.35:5:5:0.0,eq=saturation=1.05`.
- **Tried and dropped:** The first build balanced on the room alone and turned guest O's face grey (skin hue 6 degrees, chroma 7.5); the defaults 85 percent / 70 percent still left guest O's lamp-lit face grey-blue; 4 settings rendered, 60 / 85 won on every measure; 50 / 100 started turning guest G's face orange (all 10 Oct). The co-host's grade strip: the original and gamma 1.25 lost to gamma 1.4 with a lift (1 Oct).
- **How we got there:** The creator's 10 Oct ask, the AI video lab, an independent check, then guest S's options build.
- **Starting default (the creator, 10 Oct; the co-host, 1 Oct):** light effects that make the whole video look higher quality are welcome, meaning equalizing the light; the co-host's note that her lighting was too dark.
- **Receipts:** the light tool's docstring; the 10 Oct AI video lab page, section A; the options build's per-camera light-match report.
- **Where it lives:** your content rules for the permission (the footage-edits rule) and the Tella plan (`set_clip_filters` on the camera only, small moves, 2 labelled settings, untested). The tool's defaults and the fact that the `.cube` files exist for Premiere: this book only (no runbook step told the editor to run it). The per-camera route and the co-host's gamma grade: this book only.

### 20. Colour pipeline correctness (BT.709, limited range, tags)

- **Final method:** Convert every PNG patch or slide onto a BT.709 tape with `scale=out_color_matrix=bt709:out_range=tv,format=yuv420p` and measure the rendered frame against its neighbours. A drawbox fill on near-white: only `0xFFFFFF` lands within 1 level; measure fills by rendering candidates. Every podcast piece leaves limited range, BT.709, yuv420p with `-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709` (the guest U episode's render step). Restore the BT.709 tags on the final (long form A v19).
- **Tried and dropped:** A BT.601 conversion put a greenish box on 38 of 45 minutes of deck (25 Sep); `0xFDFDFD` decoded to 250 on a 253 card, and changing CRF made no difference (16 Sep); long form A v19 lost its BT.709 primaries and transfer tags until the independent check (22 Oct).
- **Starting default:** none; found by cut-reviews.
- **Receipts:** the cut-reviews of 16 Sep and 25 Sep; long form A's check of 22 Oct.
- **Where it lives:** `content/reference/workshop-edit.md`. The explicit tag flags: this book only.

### 21. Eye line to the lens

- **Final method:** An eye-line tool (ours is `footage_eye_line.py`, not shipped in this pack): `track IN.mp4 --start S --end E`, then `apply IN.mp4 OUT.mp4 --start S --end E --fix A,B --lens-ref C,D --report R.json` (C to D a stretch where he looks into the lens, or `auto`), defaults `--max-shift 0.2 --strength 1.0`; write "eye line moved to the lens, A to B s" in the edit notes so cut-review sees it. It moves only the irises inside his own lids, both eyes 1 shared shift, sideways only. Measured: the off-lens distance about halved (0.096 to 0.048 of an eye's width). Tella alternative: Layout > Adjust > Eye contact in the editor (no MCP field); the creator flips it, the machine compares 5 frames.
- **Tried and dropped (10 Oct):** a round fall-off around the iris smeared a dark trail on the white; each eye moved by its own amount (2.7 and 7.2 px) read as a squint; "60 % closer" was a signed mean hiding 1 eye overshooting. Vision's own pupil point did not follow the iris at 720p. It cannot fix a look down at a screen (the upper lid lowers) or a head turned past about 20 degrees. NVIDIA Maxine, Descript, CapCut: untested.
- **How we got there:** The AI video lab, an independent check; open item: the lens position as a function of head turn, not built.
- **Starting default (the creator, 10 Oct):** integrate both footage edits, the eye line and 1 regenerated word, each noted in the edit notes.
- **Receipts:** the eye-line tool's docstring; the 10 Oct AI video lab page, section B.
- **Where it lives:** your content rules (footage edits) and `.claude/skills/cut-review/SKILL.md` (the edit-notes duty); the Tella route. The tool usage and its limits: this book only. No record found of it being used on a shipped video.

### 22. Background shift with a swoosh

- **Final method:** A background-shift tool (ours is `footage_bg_shift.py`, not shipped in this pack): `apply --video V.mp4 --window A,B --anim ANIM.mp4 --in T1 --out T2 --output OUT.mp4 --sfx WHOOSH.wav` (a recorded whoosh, required since 29 Oct; defaults `--swoosh 0.45 --slide -230 --slide-dur 0.5 --sfx-under 10`): a Vision person matte, a 3-frame median, a wipe right to left into a HyperFrames animation, he slides aside on whole pixels, a swoosh back; 0 interior pixels changed. Only for a moment that explains something. Tella route: a 4 to 8 s time-ranged cut-out layout over our render, `transitionStyle: spring`, a catalog whoosh (untested).
- **Tried and dropped:** The "10 dB under his speech" wording was corrected: it is 10 dB under the loudest 30 percent, about 6 dB under his average (the 10 Oct check).
- **Starting default (the creator, 10 Oct):** only in some situations, as an effect that shifts the background with a transition to help explain something better with an animation, a swoosh on the visual transition, and the face kept intact.
- **Receipts:** the background-shift tool's docstring; the 10 Oct AI video lab page, section D.
- **Where it lives:** your content rules (footage edits) for the rule; the Tella plan, untested; usage only in the tool's docstring and here.

### 23. Jump cuts and how they are hidden

- **Final method:** On podcasts, filler words stay in the audio, because chasing every "um" in a two-shot makes visible jump cuts (captions drop them). Hide a join behind a card: on guest K's episode every join between tape segments sits behind a card, so the cut contains no visible jump cut (a guest bio card over the intro trim, 2 cards over the plug removal). On tutorial-2's rough cut a name card covers the jump where the company's name was cut. On multi-track podcasts the layout switch at a cut changes the frame, so a cut reads as an edit. Within a short, a reframe only at a tape join (lesson 11). Every section change gets a spoken or shown transition; an insert is announced by a pause button where the screen greys, or a zoom-out with him coming in from above. Matching framing, outfit and light across takes lets the joins read as ordinary jump cuts (the co-host, a 3-take short, 2 Sep). Hard cuts between shot types (wide, single, aerial, card) were "jarring"; transitions per cut type were named as the next job and not designed since.
- **Tried and dropped:** Cutting each short piece with its own seek held a duplicated frame at every join (25 Sep). A stream-copy concat of h264 pieces shuffles 2 to 4 frames at boundaries (8 Oct). A retake rule dropped real words in parallel lists (long form A v3, 9 Oct).
- **Starting default (the creator, 3 Sep, 13 Oct and 15 Oct; the editor, 12 Oct):** transitions cleaner and a good experience for the viewer, not jarring; a jump with no segue is jarring; he likes the pause button where the screen goes grey and the other screen shows up, anything that tells the viewer the continuity has paused. The editor's call: cut the company name from the audio and let a name card cover the jump.
- **Receipts:** the creator's reviews of 3 Sep, 13 Oct and 15 Oct; the editor's cut notes of 12 Oct; build notes of 8 Sep.
- **Where it lives:** `content/reference/podcast-edit.md` (fillers stay, transitions), `content/taste/editing-rules.md` (transitions), `content/taste/kinds/masterclass.md` (the pause-button quote), `content/taste/shorts-formats.md` and `content/reference/workshop-edit.md` (the concat and piece-cut traps). "Hide the join behind a card" as a technique: this book only. The transition vocabulary per cut type was never written.

### 24. B-roll placement

- **Final method:** Shorts editor: user B-roll goes in the top band over the card, covered with a black band for the whole window extended to the start of the next beat; landscape B-roll full bleed `scale=-2:864,crop=1080:864`, portrait `scale=-2:824` centred; bright B-roll full bleed so the subtitle sits on the dark edge. Generated video is never called b-roll: it is "story animations", visual aids of what the creator says. Cards on screen only while they animate with a purpose; between beats go full screen on the speaker.
- **Tried and dropped:** Omni animations as mood or metaphor b-roll, rejected twice (24 Aug: animations that help a person learn better, not b-roll that just keeps a person watching). A card reappearing at the B-roll's edges for 1 to 2 frames. A white subtitle on white B-roll.
- **Starting default (the creator, 21 Aug, 24 Aug and 27 Oct):** "B-roll" is not a name for generated video; animations teach, they do not fill; the top card stayed on screen too long without doing anything (a card only while it moves).
- **Receipts:** the creator's reviews of 21 Aug, 24 Aug and 27 Oct.
- **Where it lives:** `.claude/skills/shorts-editor/SKILL.md`, `content/reference/media-gen.md`, `content/taste/shorts-profiles.md` ("Card only while it moves"). The co-host's open questions on B-roll sources (15 Oct): unanswered.

### 25. Frame rate

- **Final method:** Podcasts output at `out_fps` 24 by default (the guest U episode build), with a VFR Riverside track brought to 24 by the fps filter (the host's track on that episode had 51 frames missing at 534 to 734 s). Shorts render at 30 (the wave1 builder, `-r 30`); every piece of tape is a whole number of source frames re-stamped on the 30 fps grid with its audio trimmed to match. Every looped still gets `-framerate 30`. Omni returns 24 fps; slowing the input 0.8x gives true 30 but loses the locked camera.
- **Tried and dropped:** A 29.997 fps iPhone tape plus a per-piece `fps=30` doubled a frame at joins (3 Oct). `-loop 1` stills default to 25 fps, stretching masked windows 20 percent (28 Sep). The co-host's older shorts shipped at 25 fps (fixed 1 Oct in her compose script). Guest X's podcast ran at 30000/1001.
- **Starting default:** none; mechanical.
- **Receipts:** the shorts-editor skill; build notes of 3 Oct; the co-host's fix of 1 Oct; the guest U episode's state file ("The tape").
- **Where it lives:** `.claude/skills/shorts-editor/SKILL.md` and `content/reference/media-gen.md` for the looped-still trap and Omni's 24 fps. The 24 fps podcast default, the VFR handling and the 30 fps re-stamp: this book only.

### 26. Encode settings (CRF, hardware encoder, joins)

- **Final method:** Podcasts (the guest U episode build's encode settings): `h264_videotoolbox` on the Mac, bitrate-driven (no CRF), 8 Mbps final and 14 Mbps intermediates, maxrate 1.5x, bufsize 2x; libx264 `-preset fast -crf 20` final / 17 intermediates elsewhere; intermediates carry PCM audio in .mov, AAC made once at the end. Shorts: libx264 `-preset slow -crf 17` final, `veryfast -crf 14` working copies (the wave1 builder). The finalize step switched to libx264 veryfast crf 18 on a measured report (135 s to 68 s). Light tool: libx264 crf 14. Joins: never stream-copy a concat of h264 pieces, join with 1 re-encode; `setsar=1` on every join input; refuse a join output under 1 MB. A stalled videotoolbox piece retries on libx264, 3 attempts. The verify loop flags `oversized` (a CRF 18 encode of a 3.7 Mbps webcam tape heading for about 6 Mbps) and steps CRF up 3 at a time, stopping at 23.
- **Tried and dropped:** videotoolbox deadlocked at the flush of short pieces about 1 run in 3 (guest G's run 4, 12 Oct). A stream-copy concat (8 Oct). A mixed SAR of 108:107 left a 0-byte v9 file that the assembler accepted (long form A, 16 Oct). AAC intermediates put 0.42 s of drift into a 48-clip stream-copied concat (guest D's episode, 9 Sep).
- **Starting default:** none; mechanical.
- **Receipts:** guest G's run 4 notes (12 Oct); long form A v9 (16 Oct); guest D's episode (9 Sep); build notes of 8 Sep and 16 Sep; the guest U episode build's encode block.
- **Where it lives:** `content/reference/workshop-edit.md`, `content/reference/podcast-edit.md` and `content/reference/verify-loop.md` for the concat ban, the deadlock warning and `oversized`. The encoder numbers: `content/reference/podcast-edit-runbook.md` says "the encode parameters" should stay but never states them; they are here. The SAR fix and the libx264 retry: this book only.

### 27. 4K sources and proxies (540p)

- **Final method:** Review boards play web proxies at 540x960 (about 2 MB each) with the full resolution linked per card (4 Sep). Paper-edit pages served from a local server with 540p clips (the co-host, 7 Oct). Big sources are shrunk for transfer (guest P's screen share 4K to 1080p, 851 MB). iPhone 4K HDR (HLG, portrait by metadata, VFR 29.80): tone-map after scaling (367 s to 142 s per 2 minutes of working copy). Thank-you videos to guests go as 1080p MP4, not 4K HEVC MOV (the Drive player showed black, 27 Oct).
- **Tried and dropped:** An overnight job made 540p copies of every recent recording on the hardware encoder (`scale=-2:540`, `h264_videotoolbox -b:v 2M`), but no script or skill read the bank and it held 20.7 GB on a full disk; switched off 22 Oct.
- **Starting default (the creator, 22 Oct):** trash the bank and stop making them. Make a proxy only for a surface that reads it.
- **Receipts:** the overnight job's comment; build notes of 4 Sep, 25 Sep, 30 Sep and 27 Oct.
- **Where it lives:** this book only. Nothing in the runbooks or taste.

### 28. Tella as the editing surface (layouts, zooms, exports)

- **Final method:** The editor's chain for a tutorial, in his words: a Tella rough cut with zooms, then the cut into Claude to check repetitions and suggest animations (1 to 3 h), then After Effects for the intro, cards, arrows and subject-switch animations (about 4 h), then export (1 h). For the machine: the Tella MCP route is mapped but untested (not signed in as of 28 Oct): `add_layout` / `update_layout`, `cameraStyle: cutout`, `generate_auto_zooms`, `set_clip_filters` for light, `export_video` with `granularity: tracks` or `raw`, `resolution: 4k`, `fps: 30 | 60` for a local finish. Camera and screen come down as separate files on 1 clock (tutorial-2: camera 1280x720, screen 3024x1964). Short intro clips come from Tella's own per-clip export, never from cutting the joined recording (the word-timed cut trimmed each clip 0.16 s short at both ends). Tella's og image is the recording's first frame, never a thumbnail. Tella records computer audio only when a video needs it, checked before every record.
- **Tried and dropped:** Recutting the joined Tella recording at detected joins (stopped on the creator's call, 3 Sep). Using Tella's preview image on a video card (22 Oct, "really sloppy").
- **Starting default (the creator, 3 Sep and 10 Oct; the co-host, 22 Oct):** intro clips come from Tella's own per-clip export ("Separate clips (.zip)", All clips), never from cutting the joined recording; dive deep into the Tella MCP and explore it; the og image is never used as a thumbnail.
- **Receipts:** build notes of 3 Sep, 4 Sep and 8 Oct; the co-host's review of 22 Oct.
- **Where it lives:** `content/taste/editing-rules.md` (the og-image rule). The Tella MCP map, the editor's own chain and the computer-audio check: this book only (in the reference setup they sat in a Tella doc and the editor's own night notes). The per-clip export rule: this book only (plus a small script there that unpacks Tella's clip zip).

### 29. Sync between picture and sound (a picture problem in practice)

- **Final method:** Prove sync against the original tape, the way a player reads the file, at every camera piece; measure offsets sample-accurately, not by envelope; name the audio master as a constant (`AUDIO_MASTER`); a generated or cropped angle is lined up by its audio, not its first frame.
- **Tried and dropped:** Guest G's run 4 ran 1.5 to 2.3 frames behind the audio for all 29 minutes and `verify.py` passed it, because it compared only stream durations (13 Oct). Guest Z's clips out of phase: 2 recordings on different clocks, about 7.4 s apart and drifting 0.42 s (18 Sep). The 10 Oct A and B angle files 1 frame early.
- **Starting default (the co-host, 22 Oct):** her catch, 3 minutes 49 seconds into a cut, that the video was not synced with the audio, now rule 11 of the editing rules.
- **Receipts:** the co-host's review of 22 Oct; guest G's run 4 check (13 Oct); guest Z's build notes (18 Sep).
- **Where it lives:** `content/taste/editing-rules.md` (rule 11). The `AUDIO_MASTER` lesson and the duration-only verify gap: this book only.

---

## From the co-host's channel

### 30. Two Tella exports of 1 timeline share a clock (added 29 Oct)
- **Final method:** the deck export and the camera export of 1 Tella timeline sit 46 ms apart, so a deck-to-camera switch is a source swap at the same second; a camera row must cut from the camera export or it renders Tella's blank page (a `verify_cut.py` check fails on it).
- **Receipts:** the co-host's long-form steps.

### 31. Cards placed off the face by measurement
- **Final method:** a `card_place.py` step finds her face on 3 frames (a skin-tone blob in YCrCb), tries left and right at 5 heights, keeps the least overlap, and never lets 2 cards share a box.
- **Receipts:** the co-host's note of 17 Sep.

---

From the 27 to 29 Oct podcast shorts build (added 29 Oct evening; "fix N" is a numbered entry of the build log, whose lessons are in `examples/podcast-shorts-pipeline/README.md`; the code is `examples/podcast-shorts-pipeline/pipeline.py`):

### 32. Every panel is solved, never placed and clamped (`solve_geo`)
- **Final method:** each panel gets a scale and a top row that satisfy the rules at once: the crown inside with 2% above it (crown = the Haar box top minus 0.55 of its height, taken from the highest brow seen); real footage down to `BLUR_TOP` 1640 on the bottom panel and to its own foot on a top panel; the run-over above the tape filled with ground (drawn looks) or the blurred picture (Instagram looks), only as tall as needed; the mouth of the lowest lean over 1500; the panel's chin, mouth and lip bounds; `face_px` taken as close as the rules allow. When the rules cannot all hold, a fixed relax ladder gives way in order: relax 0.5 keeps the mouth, lip and chin bounds with the reach softened to 1536; relax 1 drops those bounds; relax 1.5 softens the reach to 1536 again, still with no run-over; relax 2 allows a run-over above the tape (up to 0.6) and asks the full 1640 again; relax 2.5 softens the reach once more; relax 3 drops the crown margin and the collar; relax 4 goes ground-sided (narrower than the frame). The softened steps are `SOFT_REACH` (0.5, 1.5, 2.5). A top panel never softens its reach. The check `blur_bottom_ok` reads each piece's real reach; `SOLVE_V` is in every piece's cache key.
- **Tried and dropped:** placing each crop by a fixed share (cy, ff) and clamping it (fixes 70 to 81): where the footage stopped fell out of the clamps, so round 1 had blur over 26 to 32% of the frame on 14 of 14 renders (fix 82, round 1 cause 1); a mirrored blur above the host's head for room under the title (fixes 76 and 77), which read as more blur; a full-width panel too short for the head pillaring over its own blur. Then 2 solver bugs: relax 2 kept the 1536 softening though a run-over gave the full reach, and `face_on_frame` dropped `need_used`, so the check failed every softened piece (fix 196, guest S's F3); guest C's M2 chin sits 90 source px above the foot of a 720p tape, so with footage to 1640 the mouth could not clear the captions until relax 0.5 existed (fix 198).
- **Starting default:** round 2 (faces about 50% bigger, blur low) and round 3 (the face box full width, blur stays low), `content/taste/shorts-formats.md`.
- **Receipts:** build log fixes 82, 83, 171, 196, 197 and 198; `pipeline.py` `BLUR_TOP`, `SOFT_REACH`, `SOLVE_V`.

### 33. The stacked question hook on the Instagram look: crown under the title, collar inside, nobody small
- **Final method:** the hook host carries `crown_min` (the title stack's foot: 238 + 94 a line + 24) and `collar_max` (the lowest chin plus half a box); the collar is asked only down to the tape's own bottom, because the host's webcam picture ends at his chin or collar and a collar below the tape cannot be shown (fix 230: guest S's episode, about 100 px of neck is all the tape holds). `ig_hook_seam` searches the seam in 8 px steps from the full-width need down to 1160, solving both panels of every hook piece as the build cuts them; the seam whose smaller face is biggest wins (a ground-sided or relax-3 panel counts 40 px less). When the smaller face still solves under 272 px (`IG_Q_FULL_BELOW`), the question plays full frame on its own speaker (`question_full`), never on a duo short. Checks: `title_crown_ok` (the crown 24 px under the page's measured title foot).
- **Tried and dropped:** the host's face at 421 px with only the eyes held under the stickers, the title's lower sticker on his hairline (guest O's F3 round 2, fix 92); a seam rule that sized the questioner at a fixed 300 px (fix 201), which fired on guest C's F1 story-proof duo and shrank her for 50 s (fix 204), replaced by the search (fix 221); 300 px as the full-frame line, which would flip every hook in the set (fix 234); guest Q's F1 stacked at 276 and 270 px, the most 3 rules allow (title over the crown, collar inside, mouth over the caption), set to `question_full` instead (probe 490 and 676 px; its render was still pending when the book was written, fixes 231 and 233). The flip to full frame needs the faces, so `pipeline.py --plan` does not show it; the build log does (fix 234).
- **Open:** fix 230's premise that the host's webcam picture ends at his chin is disputed: a later check of guest S's F3 found the tape holds his neck, white collar and suit below the chin, shown in the introduction at 20 to 28.5 s (its round-3 verdict, fix 1). Re-measure the tape before trusting "the collar is not there". Builder H (fixes 236 on) is changing the duo shorts; re-read the log before copying the "never on a duo short" rule.
- **Starting default (the host, 28 Oct, round 3):** never cut half the face off: in the question-first clip the chin, the neck and the shirt collar must all show; nobody is a small circle. The conductor read the creator's note on a different style (the co-host asks the question, then the guest answers, about where the co-host's introduction goes) as the go for the full-frame question: a reading, not his ruling on face size.
- **Receipts:** build log fixes 92, 172, 201, 204, 221, 230, 231, 233 and 234; the round-3 verdicts on guest Q's F1, on guest S's F3 (an earlier and a later read) and on guest X's F2 (passed at 276 and 277).

### 34. A narrow crop sits over its own blurred picture, centred on the face; never a black band or pillar
- **Final method:** on an Instagram panel (`bounded`) a crop narrower than the frame sits over its own crop stretched to the whole panel, blurred (boxblur 30) and dimmed (-0.12), so the sides and any run-over are the blurred picture; it is taken symmetric about the face. A person carries `face_region` (where Haar looks, the tight hint) apart from `crop` (the region the crop may use), so a two-shot can widen without the detector wandering. The drawn looks keep their ground colour.
- **Tried and dropped:** ground pillars and a run-over in #101010, a flat black band 0 to 520 and 25 px black pillars beside the host (guest Q's after-M31, round 3), guest S in a black box (guest S's F3, round 3), on the conductor's word "no black band or pillars ever" (fix 228); a narrow crop that took the whole hint with his face at its left third (fix 229, the hint widened to [280, 0, 1000, 720] with the name tag at x 15 to 275 still out); 405 px hints on a phone two-shot that were both the Haar region and the widest the crop could go (fix 224).
- **Open:** the blurred, dimmed sides still read dark on some tapes: guest S's F3 render shows guest S in a 598 px box on a near-black navy ground that reads as black pillars, and a dark run-over band at y 0 to 172 (its round-3 verdict, fixes 0 and 3); guest Q's after-M31 shows a dimmed strip at y 0 to 28 (its verdict, fix 1). The reviewers' fix: no -0.12 dim on the run-over, a 40 px feather at the box's edge.
- **Receipts:** build log fixes 224, 228 and 229; the earlier round-3 verdicts on guest Q's after-M31 (fix 0) and guest S's F3 (fix 1).

### 35. Hand-measured face boxes, lean boxes and the safe-face override
- **Final method:** a hand box is measured on gridded full-resolution source frames in the Haar convention (brow to mouth, square), per named layout or lean (`layout_face`); a lean that moves the head gets its own time range through `layouts` with its own box (guest X's F2: the `lean` layout runs 570.5 to 575.8 s, fix 126; its box [550, 360, 132, 132] was measured on frames 573.0 to 575.2 s, fix 225). The safe-area check's face read can land on a neckline, a white shirt or the blurred extension: a failing box that overlaps the pipeline's own face box by under a third while the mouth is over 1500 is listed in `safe_face_override`, counting every named crop's box.
- **Tried and dropped:** hand boxes brow to beard (420 tall) against bounds set for Haar (the build log's hand-box note); a lean box 90 source px above the real face, which framed him low (fix 225); a request for a face override on guest O's F2-hook2 that would change nothing, because the box was right and the tool's 'face' was the guest's neckline (fix 127).
- **Receipts:** build log fixes 54, 89, 126, 127 and 225, and the hand-box note.

### 36. Story-proof (duo) shorts on the Instagram look end full face
- **Final method:** `duo_tail_full`: a duo piece never runs in the credit's last 6 s; one lying in them goes `answer_full`, one straddling the line is split at the last word boundary before it (within 1.5 s), the tail contiguous for sound and captions; a cut, no crossfade.
- **Tried and dropped:** the duo to the end, with the guest's low face under the credit at 1400 (guest C's F1, `credit_face_ok` false, fix 204). Still open on guest C's F1 round 3: 51.5 s of stacked duo with nobody full width until 52 s; builder H (fixes 236 on) is changing it with `duo_pieces`, so re-read the log. Also open (fix 232): this cut and the `ig_between` card rule (fix 193) still count their 6 s from the end of the short, while the credit now ends where an introduction starts, so on a short with an introduction they can sit a few seconds early (untested).
- **Receipts:** build log fix 204; the round-3 verdict on guest C's F1, fix 2.

### 37. A darker face is lifted on its own track, measured against the other faces (added 2026-11-07)
- **Final method:** measure the mean face luma of each speaker on a few frames of their own track; where one face sits well under the others, lift that track alone with a gamma move (a host at a mean face luma of 79 against a guest's 124 got `gamma 1.25`), then judge it on a 1-frame-a-minute sheet beside the others. A gamma lift moves the mid-tones more than the whites; that it reads more natural than a flat brightness add is the usual reason given, untested on this tape. On stills, a lift that only equalises a brightness number can drain a warm face to pale (`content/taste/thumbnails.md`, two real photos matched on the skin), so judge on the frame sheet by eye, never by the number alone.
- **Tried and dropped:** nothing else was tried on this episode.
- **Receipts:** the editor's work log, 2026-11-05 16:18 and 16:24 (the hook sample's frame sheet: "light lift reads natural").
- **Where it lives now:** here. A general light match across a whole video is the footage tools' job (`editing-rules.md`); this is the per-track case.

### 38. Overhead light on a face cam: a key light that follows the face, never a curve on the whole frame (added 2026-12-25)
- **Final method:** face landmarks per frame (Apple Vision, half size, smoothed over about 3 frames), soft masks for the eye sockets, the lower face and the forehead, and a brightness-only gain in linear light so every pixel keeps its hue. Eye sockets up to +0.8 stop, lower face +0.16, a hot forehead down 0.4. An ellipse at the open-eye height protects the irises, so a blink keeps its cover. The room's colour measured unchanged. About 4 minutes of compute per minute of 1080p, plus 2 for the face read.
- **Tried and dropped:** a shot-matching light tool (it matches shots, it does not relight: the face went 4 to 5 L* darker); a whole-frame shadow curve (it lifts the coloured things behind the person too and looks flat); a shadow lift inside the person's cut-out (kept the room, but lifted the irises 10 L* and wobbled on fast moves); an eye mask that followed the lid (closed lids went bright on every blink).
- **Not tested:** AI relighters. They need a large graphics card or a cloud upload of your tape, and they redraw pixels, so the face can drift.
- **Cheaper than all of it:** put a light in front of you instead of above you.

### 39. Trimming a screen recording so only the app shows (added 2026-12-25)
- **Final method:** cut off the menu bar, the tabs, the address bar and any coloured capture outline before anyone reviews it. On a 2940x1912 laptop recording: about 76 px off the top for an app window, about 240 for a browser, 10 to 12 on the other sides.
- **Trap 1 (Tella):** a layout's picture box is fitted to the uncropped recording, and the cropped picture sits centred inside it. A box the size of the frame leaves a white margin that you cannot see on a white page in a small preview. Make the box bigger than the frame and check at 1280 px or wider.
- **Trap 2:** a clip can change app halfway. One clip was trimmed from a single frame that showed one app and was a browser for 60 of its 72 seconds. Pull a frame every 3 s before choosing the trim.

### 40. Cut a short from the camera file, never from the published video (added 2026-12-25)
- **What failed:** a 9:16 column cropped around the face out of a finished 1080p video. The face filled the frame, the labels sat on the forehead, and white captions vanished on the white screens.
- **What works:** the camera's own track, a crop solved per piece (32), and on a screen stretch a boxed caption or the screen on top with the face under it.

### 41. The screen stays when the words are about the screen (added 2026-12-25)
- **Final method:** before putting the face full frame, look at the screen under that line. If the creator zooms, scrolls or points there, the screen stays. A first pass that chose layouts from the words alone hid the very thing being pointed at.
- **The spot they name is highlighted.** When the creator names or reads something on screen and their own mouse is not on it, highlight it for as long as they talk about it. Walk the transcript for every on-screen thing they name and look at that second.
- **A small zoom on the mouse** (about 1.2x) while something is shown on screen; a bigger one feels rough.

### 42. The first frame is clean (added 2026-12-25)
- Look at the first seconds for anything in shot that is not the subject: a desk edge, an object beside the board, clutter on a shelf. Crop in or paint it out on the first frame at least. A rough look further in is fine; a rough first frame reads as unprofessional.

### 43. Take the separate tracks, not the composed file (added 2026-12-25)
- A share link gives you the composed picture, which may already be zoomed until the edges of the screen are gone. Export the separate tracks (screen and camera) when the tool offers it. They can run 1 to 2 frames ahead of the composed file: compare the camera square at plus and minus 2 frames and correct per clip.
- A frame "from the video" comes from the final export, not the raw tape: tints and labels may exist only there.

### 44. iPhone HDR clips that come out neon (added 2026-12-25)
- **What goes wrong:** an iPhone films in HDR by default (HLG, Dolby Vision 8.4). A home-made table that converts it to normal colour can come out far too bright and neon, greens and oranges above all.
- **What worked:** convert first with macOS's own tool, then edit the result: `avconvert --source <in.mov> --output <out.mp4> --preset Preset1920x1080`. It gave true colours.
- **How sure:** reported by 1 user on their own clips, not measured by us. Convert 1 clip, put it beside the original on the phone, and look before you do the rest.
- **How to tell a clip is HDR:** `ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer <file>` prints `arib-std-b67` for HLG.
- **Or skip it:** turn HDR Video off in the iPhone's camera settings before filming.

## Lessons that had no other home before this book (29 Oct 2026), and what still waits on a ruling

In the reference setup the editor's sessions would not have found these, because they sat only in a work-log row, a research or lab page, a build folder, the co-host's project folder, a script docstring or the editor's own night notes. If you adopt one, give it a home in your taste files or your runbook:

1. **How to cut a real-pixel second angle** (sentence or breath, hold 3 to 8 s, 1 slow push per point, never past 1.5x on 720p, align by audio): only the 10 Oct virtual-angles lab page. The runbook also called a generated side angle "unproven", stale against media-gen. **[Fixed 29 Oct: the runbook now points to the 28 Oct test]**
2. **Tella's camera track is 720p even when the export is 4K; the iPhone used as Continuity Camera is the suspect**: work-log rows only.
3. **The automatic face-read rule for layouts** (70 percent of median luma, no eyes where eyes usually are, 3 of 5 seconds, Haar eyes not alone): only an episode build's docstrings; podcast-edit.md still said "marked by hand". **[Fixed 29 Oct: podcast-edit.md now names the automatic read]**
4. **The frame-reasons step** (`frame_reasons.py`, a reason per stretch): 1 episode build only.
5. **Shorts face geometry** (crown 0.55 of the Haar box, the highest brow, the chin loop to 1.6x, `crop_hard`, the pillar, hand-measured bubble crops because Haar's 230 px minimum misses webcam faces, `layouts` per time range on composed files): only the shorts build log and `pipeline.py`.
6. **The medallion route for tiny Zoom tiles** (2.5x, accent border, a darkened stretched tile under it): build log fixes 50 and 58 only.
7. **"Faces 50 percent bigger" collides with the caption block and needs a layout reset; blur is 15 percent in code vs 20 percent in taste**: the build log only.
8. **Reframe only at a tape join, never at a silence trim; follow a lean-in as 1 slow move**: only a consult short's v4 framing script and work-log rows.
9. **zoompan duplicates frames (18x on guest X's source); a punch-in is a hard cut to a tighter crop; a push-in on an insert must be 1 continuous piece; the 4 percent cap**: a shorts build comment, the co-host's assemble script, work-log rows. Unresolved conflict with workshop-edit.md (stills never push in).
10. **Movement research** (push, auto-zoom and handheld numbers; never regenerate pixels that carry captions; screen zoom before captions; Gemini as a move reader): only the 27 Oct research page. No ruling yet.
11. **Prompt zoom from the box's top-left with a yellow highlight at 1.2x, the mouse highlight on the record, zoom into podcast screen shares**: the editor's own night notes and quotes in `kinds/masterclass.md`; not a rule in any taste file.
12. **Screen full frame with the face in a corner; the face never covers the prompt; the full face for the key-lesson line**: the editor's own night notes. `kinds/tutorial.md` and `kinds/masterclass.md` do not carry it.
13. **The co-host's PIP and split-view method** (`pip_place.py`, split at 1300 wide, the bubble 2.15x, Tella's box 527x513): her project folder only.
14. **Tutorial shorts layouts A/B/C in pixels and "mixed by moment"**: the build log and `tutorial_look.py`, plus a work-log row.
15. **How to run light matching and use the `.cube` files in Premiere; the per-camera LUT on multi-track podcasts; the 60/85 defaults and why**: the tool's docstring, the AI video lab page and an options build. No runbook step.
16. **Eye-line tool usage and limits** (sideways only, about half the distance, the edit-notes line): the tool's docstring and the lab page.
17. **Hide a join behind a card / a name card over a jump**: work-log rows only. The transition vocabulary per cut type the creator asked for on 3 Sep was never written.
18. **Frame rate defaults** (podcasts 24 fps, the VFR handling, shorts re-stamped in whole frames on the 30 grid): build code and work-log rows.
19. **Encoder numbers** (videotoolbox 8 / 14 Mbps, libx264 crf 20 / 17 for podcasts, crf 17 slow for shorts, PCM intermediates, `setsar=1`, the libx264 retry on a videotoolbox stall): code and work-log rows; the runbook names "the encode parameters" without giving them.
20. **540p proxies are off since 22 Oct, and why**: an overnight job's comment only.
21. **Tella per-clip export, never recut the joined recording**: work-log rows only.
22. **Name the audio master; duration-only sync checks pass a 2-frame drift**: work-log rows only.

Not reached: the transcripts of the live review sessions behind each ruling (cited through the notes and taste files that quote them, not re-read); the work-log search returned only the 40 newest rows per word, so older rows came from a direct search and a few may be missed; the editor's own machine and his Premiere and After Effects projects were not on the machine the sweep ran on, so lessons that live only in his editing software are not here.
