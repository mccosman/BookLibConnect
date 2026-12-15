---
name: "book-to-documentary-series"
description: "Marcos's Sacred, Secular & Society book-to-documentary YouTube show system: series/episode workflow, blind-spot method, audio-first production, house look, locked styles (incl. STYLE 5 FERN clips and STYLE 6 FERN 3D / ATRIUM Blender scenes), Vintage Dossier assembly, and the full upload package."
---

# Book-to-Documentary Series (Marcos's show system)

> **FERN 3D / ATRIUM TRIGGER (STYLE 6):** when Marcos says "Fern 3D," "Atrium," "Blender scenes," "the poly scenes," or gives a script for the 3D scenes, open `references/fern-3d/FERN_3D_PLAYBOOK.md` FIRST. Then run `scripts/fern_scene_plan.py` on the script (5–6 scenes under 10 min, 8–10 for 10–15 min) and `scripts/fern_estimate.py` (time, cost, and which Claude model per step). Show both before building. Build with the tutorial's 5 steps: real assets, a real character model, Mixamo motion, the critic agent (`references/fern-3d/CRITIC_AGENT.md`), then the camera look. Use `references/fern-3d/TOOL_REGISTRY.md` for the cheapest-best tools, and update it whenever Marcos adds a tool. Never faced 3D for living people (fern's own rule). Never deliver placeholder or mannequin renders as Fern 3D.

> **FERN TRIGGER:** when Marcos says "Fern," "Fern style," or "make N Fern clips," open `references/fern/FERN_PLAYBOOK.md` FIRST and follow its section 1 step by step. Look at `references/fern/frames/` before writing prompts. Finish every still with `scripts/fern_clip.sh`. Red-on-black is his favorite ("Red is FIRE").

Marcos turns serious books into narrated YouTube documentaries. He is never on camera. Each book is a **series**, and each chapter is an **episode**. (Always say "series," never "season.") The style is the BLK SHEEP cumulative case: stack the evidence, connect what nobody connects, then reframe.

- **Series 1:** *American Heretics* (Copulsky).
- **Series 2:** *White Women's Rights* (Newman).
- **Series 3:** *Liberal White Supremacy* (Beeman, 2022). Done: 8 parts plus endnotes.
- **Series 4:** *Leaving the Shadows* (Fanny Brewster, *African Americans and Jungian Psychology*, Routledge 2017). All 10 parts written (Ch. 10–11 combined as the finale).

**NO 10-MINUTE CAP (Marcos's rule, Dec 10 2026):** VideoExpress only **makes** the clips, images and lip-syncs. Every episode is **assembled in the Vintage Dossier engine** (build prompt v40), so VideoExpress's 10:00 merged-export limit no longer limits episode length. Length follows the script; keep 8:00+ so mid-rolls work. Never cut narration just to fit 10:00. Any older line in this skill that says "under 10:00" refers only to a VideoExpress hand-assembly fallback.

**BUTTONS vs STYLE NAMES (Marcos's rule, Dec 10 2026):** VideoExpress's Image Type dropdown has only **Human · 2D · 3D · Photorealistic (Cinematic) · Other**. Our names ("CGI v2", "Mannequin", "Glowing Route Map", "VOX Field Notes") are labels, never buttons. Every scene in every pack states **STYLE: <our name>**, **REFERENCE IMAGE: <file>**, and **Image Type: <one of the five>**. Never write "CGI v2 settings" as if it were a button.

**CURRENT MASTER FILES (Dec 10 2026) — use these, newest wins:**
- **The prompts folder:** `/Volumes/maxone/6. Coseman Buisness Ideas/Youtube Book To Documentary Series/Prompts and CGI & 3D v2 (Fern-Style) Stills/` holds:
  - `SSS_EPISODE_BUILD_MASTER_PROMPT_v40.txt`: the **episode build prompt** (Vintage Dossier assembly, no 10-minute cap, points to v48 styles; replaces v39)
  - `CHATGPT_MASTER_PROMPT_ADDENDUM_v48_LOCKED_STYLES_WITH_REFERENCES.txt`: **the 4 locked styles**, each with its reference image, real Image Type button, and the exact original image + video prompts that made the clips Marcos loved. **v48 wins on how those styles are prompted.**
  - `CHATGPT_MASTER_PROMPT_ADDENDUM_v47_FERN_STYLES_PACING_RETENTION.txt`: pacing, image counts, retention, text-in-frame (its style recipes are superseded by v48).
  - `CHATGPT_MASTER_PROMPT_ADDENDUM_v43_UNIFIED_3D_VOX_ROUTING.txt`, `..._v44_3D_RENDER_AND_MOTION_BIBLE.txt`, `..._v45_CLAUDE_USAGE_ESTIMATOR.txt`, `..._v46_FACED_3D_AND_PACING_BIBLE.txt` (fern's 70 shot types U1–U70 and recipes R1–R10)
  - **`Style References/`**: `STYLE_1_CGI_v2_FernStyle_REFERENCE.png`, `STYLE_2_3D_Sculpture_Mannequin_FernStyle_REFERENCE.png`, `STYLE_3_Glowing_Route_Map_FernStyle_REFERENCE.png`, `STYLE_4b_VOX_Field_Notes_Collage_REFERENCE_full.png` (+ `STYLE_4_...` end frame), and each style's original `_CLIP.mp4`.
  - the three CGI v2.3 stills and `Side-by-Side vs Fern/` (history; v2.3 is now an alternate only)
- Older files: v39, v36 and v37 sit in `Youtube Book To Documentary Series/Series 1_The War Before Civilization/`.
- **Template pack:** `Series 1_The War Before Civilization/S1E7Revised New Claude Clips/S1E7_Prompt_Pack_StepByStep_v3_LockedStyles.md` (5 CGI v2 + 5 Mannequin + map + 2 VOX + manuscript + diorama, all 8–10 s, real buttons, reference routes). v2 of that pack is superseded.
- Read the full file from that folder whenever you need more detail than this skill holds.
- When Marcos says "plug in the prompts," hand him v40 (for a new Claude episode chat) and v48 + v47 (for ChatGPT) and remind him: one Claude chat per episode, attach the 3 narration files, paste v40 below the line, fill the [brackets].
- New addenda go in the same prompts folder; the next number is v49.

**Visual rule (updated Nov 29 2026, extended Dec 10 2026):** a book series is no longer photoreal-only. Each episode uses the **house look** (see "Visual consistency" in the Audio-first production workflow): Paper Press board clips for text and evidence, the 4 locked styles and ChatGPT image families for pictures, photoreal for lip-syncs. Repeat the style block in every prompt, and remind Marcos to set YouTube Studio's **"AI use"** setting to YES at upload.

The full human-readable manual is a Claude Doc called "Show Manual – Book-to-YouTube Documentary System." Project progress lives in each series' Notion research page. Read those first when resuming. For hands-on build days, the Claude Doc "Build Day Walkthrough – VideoExpress + MotionVid" has the click-by-click steps; when Marcos says "let's build [episode]," coach him one box at a time, giving one ready-to-paste block per box.

## The 4 locked styles (addendum v48, Dec 10 2026 — Marcos: "these 4 blew me away")

Use the ORIGINAL prompts below word for word as the style block; change only the scene words. The later "CGI v2.3 crisp Unreal Engine 4" rewrite matched fern's measurements better but Marcos preferred the original look, so v2.3 is an alternate only.

**Using a reference image (say which route in every scene):**
- **Route A, ChatGPT (closest match):** upload the style's REFERENCE.png to ChatGPT with "Match the visual style of this reference image exactly (lighting, palette, materials, render look) but show a new scene:" + the IMAGE prompt. Bring the still into VideoExpress via **Use from Library**/upload as the opening frame, set the Image Type, paste the VIDEO prompt.
- **Route B, VideoExpress only (people and mannequins):** tick **Use Consistent Character** and attach the reference PNG as the Reference Photo, set the Image Type, paste IMAGE + VIDEO. Works for Styles 1 and 2.
- **Route C, prompt only:** the locked prompts made the originals with no reference.
- The image model doesn't know our style names; the locked style block carries the look.

**Common buttons for all four:** Creative mode ON · "Automatically enhance my image prompt" OFF · Advanced Mode ON · "Automatically enhance my video prompt" OFF · Video Only (No Sound) ON · Manual Video Length 8–10 s.

### STYLE 1 — CGI v2 (Fern-Style) · Image Type **3D** · reference STYLE_1
A 2018 story-driven console-game cutscene: stylized CG people, smooth waxy skin, softened faces, one hanging lamp with bloom, soft haze, desaturated cold grade, faces down/three-quarter/from behind. For modern-era human drama.
- **Style block (start of image prompt, exact):** "Real-time video game cutscene screenshot, stylized 3D CG character models with smooth simplified skin shading, no pores, slightly waxy plastic CG skin, softened facial detail, clean mid-poly game-engine look like a 2018 story-driven console game, soft volumetric haze and gentle bloom, slightly soft render, obviously computer-generated, not photorealistic: "
- **Closer (exact):** " Not photoreal, not a real photo, not cartoon, not Pixar, not anime. No text, letters, numbers, logos, captions or watermarks."
- **Original scene line:** "a bare cold blue-grey interrogation room lit by one hanging lamp; a mustached man in his forties in a white shirt and dark vest leans over a small table pointing a finger; across from him a young man with neat dark hair in a white collared shirt and thin patterned tie sits looking down, face in three-quarter shadow; desaturated cold blue grade, 16:9."
- **Scene-line rules:** one practical light; name the grade; name each person's clothes; faces down, in shadow or from behind; end with "16:9."
- **Video template (original):** "Continuity lock: same two stylized game-engine CG characters, same cold blue-grey room, one hanging lamp, soft haze, real-time cutscene look. SHOT 1 (0-4s) slow side track around the small table. SHOT 2 (4-8s) the standing man leans closer and taps the table once while the seated young man stays still with his eyes down; the lamp sways slightly; ends on a held frame. Audio: silence, no speech. Neither face turns to the camera. Stable form, no morphing, keep the stylized CG look."
- **Grade:** keep its soft hazy look; no extra sharpening. Fern Finish runs on it at `light` during assembly (see 6b).
- **Fix:** too real → "obviously computer-generated, mid-poly game model"; faces to camera → "faces stay down or turned away".

### STYLE 2 — 3D Sculpture Mannequin (Fern-Style) · Image Type **3D** · reference STYLE_2
Faceless bone-white clay mannequin, robe, near-black void, one soft raking key light, pool of light, haze, one red accent. For ancient, biblical, mythic, tribal, groups, anyone we must not show with a face.
- **Image prompt (original):** "Cinematic sculptural 3D documentary still: a pale matte faceless mannequin of an ancient robed elder, smooth bone-white clay surface, no facial features, one coarse dark robe with a single frayed red cord at the shoulder as the only color. Near-black void behind him, one soft key light raking from the left, deep shadow falling off into black, a thin pool of light on the floor, faint drifting haze. Shallow depth of field, matte surface with no gloss or plastic sheen, fine film grain. Only bone-white, charcoal black and one hot red accent. 16:9. No text, letters, numbers, logos, captions or watermarks." Keep every sentence; change only who/pose and the red detail. Groups: "a cluster of pale matte faceless mannequin figures in rough robes [doing X]".
- **Video (original):** "Continuity lock: same bone-white faceless mannequin, same dark robe and single red cord, same near-black void and one soft left key light, matte surface, haze, fine grain, one red accent only. SHOT 1 (0-4s) slow push-in on the figure's face and shoulders, haze drifting, light raking slowly across the clay surface. SHOT 2 (4-8s) the figure turns its head slowly toward the light and settles, shadow shifting across the void, ending on a held frame. Audio: silence, no speech. No hands appear, no people enter, stable form, no morphing; nothing moves except the figure, the light and the haze."
- **Fix:** photoreal/shiny → "unpainted matte clay, no skin texture, no eyes, sculptural mannequin, not a real person."
- **Thread variant (Marcos's idea, not yet test-rendered):** replace the red sentence with thin glowing **deep-teal (trade/peace)** and **burnished-gold (debt/tribute)** cords and the palette line with "Only bone-white, charcoal black, deep teal and burnished gold." Cords taut = tie holds; slack/fallen = broken. Test one clip first; fall back to the red cord if the cords morph.
- **Why it fits SSS:** no face means no likeness risk for living people, victims, children or sacred figures; works in any era; museum-serious; no face drift between clips. It's our own adaptation (fern's Unabomber episode is mostly faced CG). There's no 3D model file — it's a prompt recipe.

### STYLE 3 — Glowing Route Map (Fern-Style) · Image Type **3D** · reference STYLE_3
Aged hand-drawn map on dark earth, a glowing hot-red route line drawing itself to a red destination circle, raking light, dust. For journeys, raids, trade routes, "here to there" beats. No labels — exact names and borders stay on Paper Press/Dossier maps.
- **Image (original):** "Cinematic sculptural 3D documentary still: an aged hand-drawn map laid flat on dark ground, a single glowing hot red route line and a red circle marking a destination, faint drifting dust and one soft raking light across the paper, matte, fine grain. Only aged bone-white paper, charcoal black and one hot red accent (#d0312d). Overhead view, shallow depth of field, 16:9. No text, letters, numbers, logos, captions or watermarks." Template: "an aged hand-drawn map of [an unnamed coastline / lake country / desert plateau]"; never name a real country.
- **Video (original):** "Continuity lock: same aged map on dark ground, one glowing red route line and red destination circle, soft raking light, drifting dust, matte, one red accent only. SHOT 1 (0-5s) slow overhead push-in onto the map as the red route line draws itself from one edge toward the red circle, light raking across the paper. SHOT 2 (5-8s) settles on the completed red route and circle, ends held. Audio: silence, no speech. Nothing moves except the drawing red line, the light and faint dust; no hands, no people, stable form, no morphing."

### STYLE 4 — VOX Field Notes Collage · Image Type **Other** (never 2D) · reference STYLE_4b
Overhead hand-cut paper collage on cream grid paper: halftone engraving hero cutout, torn newsprint header, masking tape, one red arrow + red thread + red rubber stamp, elements drop in with stop-motion paper physics. For ideas, records, evidence, objects, "real-world human moment" beats. 10 s.
- **Image (original):** "Overhead photograph of a hand-cut paper documentary collage on cream grid graph paper with a faint pale-grey square grid. Center hero: a black-and-white halftone engraving cutout of an antique brass pocket compass with rough torn scissor edges, pinned down. A torn newsprint strip at top reads "FIELD NOTES" in bold condensed black serif. One hot red paper arrow and a single red thread link the compass to a torn map scrap of an unnamed coastline. A red rubber stamp reads "ARCHIVE". Masking tape corners, visible print grain and paper fibre, soft cutout drop shadows, generous negative space, matte flat documentary lighting. Only desaturated tan, ink black, halftone grey and exactly one hot red accent. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no mustard yellow, no watermark, no logos. no text beyond "FIELD NOTES", "ARCHIVE". Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K." Swap the hero, the 1–2-word header, the map scrap and the stamp word; long text → Paper Press.
- **Video (original):** "Continuity lock: keep the exact same cream grid paper, the same halftone brass compass cutout, the same torn map scrap, the same red arrow, red thread and red "ARCHIVE" stamp, the same "FIELD NOTES" header, rigid paper physics with small stop-motion settles, print grain and soft layered shadows, only one hot red accent. SHOT 1 (0-3s) overhead wide static: the cream grid paper is nearly empty, then the torn "FIELD NOTES" newsprint header drops in from the top and settles with a slight paper bounce. SHOT 2 (3-7s) slow overhead push-in: the halftone brass compass cutout slides into the center and pins down, then the torn map scrap slides in from the right and settles. SHOT 3 (7-10s) overhead medium static: the red thread draws itself from the compass to the map and the red "ARCHIVE" stamp presses down with a small shake, ending on the finished arrangement. Audio: silence, no generated speech. Nothing moves except the paper layers, the red arrow and the red thread; no hands, no people."
- **QC:** check header/stamp spelling on the last frame; regenerate or cover with a Paper Press label.

### STYLE 5 — FERN (Jewel Thieves look) · Image Type **3D** · Marcos approved Dec 13 2026
**The whole recipe is in `references/fern/FERN_PLAYBOOK.md`. Read it every time.** It holds:
- the "make N Fern clips" workflow
- the exact style block
- the RED-on-black template
- the approved E8 examples
- VideoExpress buttons and video prompt
- the color settings
- the never list and the approval log

The 71 reference frames are in `references/fern/frames/`, and the clip maker is `scripts/fern_clip.sh`.
- **In one line:** chalk-white porcelain skin + COLORED hair; light only from sources in the scene; rim light; haze; each shot soaked in ONE color (teal / amber / blue / purple / RED on black, mixed across a batch); heavy vignette; object close-ups; faces turned away.
- **Clip maker:** `scripts/fern_clip.sh <still> <out.mp4> <teal|amber|red|blue|purple|neutral> <push|drift|glide|still> 9`
- **Replaces** the older Fern Finish grain/bloom pass for STYLE 5 clips. Keep that pass only for Styles 1–3.

### STYLE 6 — FERN 3D / ATRIUM (hand-built Blender scenes) · Marcos requested Dec 15 2026
Real faced 3D humans in near-photoreal sets, built in Blender by Claude with code. These are the scenes fern and Atrium use for their big moments. **The full recipe is `references/fern-3d/FERN_3D_PLAYBOOK.md`.**
- **Count:** 5–6 scenes under 10 min, 8–10 for 10–15 min, placed on the most climactic beats (`scripts/fern_scene_plan.py`).
- **The 5 steps:**
  1. real assets at real scale, with one test frame per shot before any full render
  2. a properly built character model, with close-ups fixed one at a time
  3. Mixamo mocap, never AI-invented body motion
  4. a critic agent that checks every frame and gives PASS/FAIL
  5. the real-camera look: 24 fps, follow focus, haze, grain, motion blur, real handheld shake, graded with code
- **Models:** Opus for beats and debugging, Sonnet for scripts and the critic, Haiku for renders, files and logs. Say the exact "/model" switch each time.
- **Living people never get a 3D face.** fern itself uses faceless mannequins for living people in "Kids Who Hacked the CIA."
- **References:** frames from fern Dark Web King, fern Kids Who Hacked the CIA, Atrium Alcatraz and the tutorial are in `references/fern-3d/frames/`; transcripts are in `references/fern-3d/transcripts/`.

### Scene layout in every pack (v48)
`## Scene NN: <name>` → "Plays at about M:SS, under: <line>" → **STYLE** + **REFERENCE** + headline → **1. Set the buttons:** Image Type <real one> · Length · (route B note) → **2. IMAGE box** (locked block + scene) → **3.** pick the better picture → **4. VIDEO box** (locked template) → **5.** preview, render, save `S#E#_NN_VX.mp4` → **If it comes out wrong:** one fix. Put the common buttons and the reference routes once at the top of the pack.

**Default mix per pack (Marcos, Dec 10 2026, for retention):** about 5 CGI v2 + 5 Mannequin + 5 other (Glowing Map, VOX Field Notes, and house looks), every hero clip 8–10 s, alternating so no look runs long.

## Fern pacing, retention and text-in-frame (v47, still in force)

Source: a frame-by-frame study of fern's Unabomber episode ("The Hunt for America's Smartest Killer," 28:09, youtu.be/wkVygetgeRY).

### Faced-character rules (from v46; apply to CGI v2)
1. Faces almost never straight-on: head bowed, three-quarter profile, back to camera, silhouette, shallow focus, cropped. Emotion via posture and light.
2. Identity by costume lock; log each in the cast list. Age by hair and wardrobe.
3. Identity by props for unknown, anonymous or living people.
4. One practical light per scene. A recurring refrain shot.
5. Real photos pinned inside the 3D world, credited. Victims never shown; violence lives in objects.
6. Chapter color worlds: cold blue-grey for institutions, warm amber for home/lantern, teal-black night for investigators, red only for evidence marks.
- **SSS safety:** never a child's face; living people never get a CG face (back to camera, silhouette, props, name card); long-dead figures may get faced CG dramatization with faces turned away, a "Dramatization" caption and AI use YES. Native and tribal people: from behind or far away, plain historical clothing, no stereotyped costume.
- **Hidden-cut long takes:** 3–4 clips joined with First Frame, Last Frame (Save Last Frame of A → start image of B), joins hidden under a dark edge or a dip to near-black.
- **Fern shot library:** read v46 for U1–U70 and recipes R1–R10.

### Fern pacing → how many shots and images
- Measured: 260 cuts in 28:09, average shot 6.5 s, median 4.5 s, ~9 shots/min. Wave: cold open 4.4 s → titles 7.9 s → body ~6 s → escalation 5.1 s → **climax 9.4 s (slowest)** → outro 4.3 s. Fade to black at chapter boundaries and ~every 50 s. Typewriter chapter cards every ~4.7 min. Shots: faced CG ~40%, environments ~14%, objects ~14%, documents ~16%, cards ~6%, real footage ~10–12%.
- **Per 10 minutes (~90 shots):** Paper Press/Dossier beats ~22–25 (no images) · lip-syncs 2–3 · real photos 3–5 · **25–30 VideoExpress images/clips** (CGI v2 9–10 · Mannequin 6–7 · environments/objects/maps 5–6 · VOX 5–6). 15 min ≈ 38–45; 20 min ≈ 50–60. All assembled in Dossier.
- **Shot rules:** nothing static over 8 s without a move or event; 1–3 long takes per chapter; 3–4 chapters per 10 min with a typewriter chapter card every ~2.5–3 min.

### Higher retention
1. First 5 s: the hook image already moving; first line = a person, an action and a price. No logo or intro before the cold open.
2. Open a loop in the cold open; pay it off at ~60–75%.
3. Re-hook every 60–90 s, landing on a fade or style change.
4. Change look at every chapter boundary; never one look for more than ~90 s; never the same building block three shots in a row.
5. A beat every 20–30 s; a red evidence mark on the spoken word every 20–30 s.
6. Slow down for the climax; speed up the outro.
7. A refrain shot returns 3–4 times.
8. Mid-roll right after a cliffhanger at a chapter boundary.
9. A visual event every 1.5–3 s, a camera move every 4–8 s.

### Text must be fully in frame (the S1E6 fix, mandatory)
- S1E6 lost words because text sat near the edge during camera moves, typing outran the clip, a card sat on VideoExpress track 3 under track 1, or text was too thin.
- **Safe area:** every glyph inside x 192–1728, y 108–972 at 1920×1080 on every frame, including during camera moves.
- **Size:** body ≥ 40 px, labels ≥ 30 px, titles ≥ 64 px; ≤ 38 characters per line, ≤ 3 lines per card.
- **Timing:** typing ≤ 18 characters/s; full text held ≥ 2.0 s or (words ÷ 3) + 1 s before any cut; never trim a text clip shorter.
- **Contrast:** ≥ 4.5:1; never text over a busy picture without a paper strip behind it.
- **VideoExpress fallback:** text clips on track 1 only.
- **QC gate:** four frames per text beat (reveal start, typing midpoint, last letter, final frame) on a contact sheet, automated glyph-box check, then scrub the final export at every text beat. A missing word = the episode doesn't ship. Say in one line that text QC passed before sending any part.
- **Typewriter chapter card:** VideoExpress makes a blank-paper plate; the engine types the text under these rules.

### Prompt-pack header (every pack)
```
STYLE MIX: CGI v2 n | Mannequin n | Glowing Route Map n | VOX Field Notes n | other looks n | Lip-sync n | Paper Press: all text
IMAGES TO GENERATE: <total> (10-min target 25-30)
CHAPTERS + COLOR WORLDS: ...
ASSEMBLY: Vintage Dossier (no 10-minute cap)
CLAUDE USAGE (v45): Mode C default, Mode A if tight, never B
```
**Claude usage (Marcos's locked choice):** Mode C default; Mode A if tight; never Mode B.

### What the v40 build prompt adds over v39
Dossier assembly of the whole episode, no 10-minute cap line, a v48 locked-styles line, EPISODE block lines for Style mix / Chapters + color worlds / Claude usage mode, the v43–v48 file list, a FERN-STYLE section before THE SACRED BEAT, the TEXT-IN-FRAME rule, and step 3b (text QC before sending any part). Everything else from v39 is kept.

## The show's promise

Whatever side the viewer is on (liberal or conservative, believer or skeptic, Black or white), there is a part of this history nobody taught them, and it will make them uncomfortable. We pull hidden assumptions out into the open so both sides have to deal with their own biases. Never let one side off the hook, and never preach: show the receipts and let the viewer squirm.

## The blind-spot method (the heart of every episode)

For every chapter, before writing, fill in this grid:

1. **What makes the left squirm.** A hero of their side said or did something ugly, or their modern framing repeats an old prejudice.
2. **What makes the right squirm.** A "tradition" they defend was sold as proof of something ugly, or their side's founding story has a hole.
3. **What makes everyone squirm.** A pattern that both sides share and neither admits.
4. **The correct interpretation at the time.** What the words meant in their own era, so neither side can lift a quote out of context.
5. **The angle nobody connects.** Put two things side by side that nobody has paired.

Every episode needs at least one item from rows 1 to 3, plus row 4 woven through.

## Audio-first production workflow (locked Nov 29 2026; assembly moved to Vintage Dossier Dec 10 2026)

Default order for every new episode, starting from an approved script. Length follows the script (8:00+).

- **Claude:** script, voice, board clips, folder and cue sheet, and the final Vintage Dossier assembly.
- **ChatGPT** (shared master prompt + addenda, newest v48): still images (including route-A style matches), sometimes video.
- **VideoExpress:** makes the clips in the 4 locked styles and other looks, plus lip-syncs. A clip factory, not the assembler.
- **Marcos:** approves, renders the keepers, uploads to YouTube.

### 1. Audio first: COSEMAN AI narration
- **The voice:** **COSEMAN AI** in VideoExpress → Import Media / Text to Speech → **CloneVoice.ai (Text to Speech Integration)** → Category **Cloned** → Voice **Coseman AI**, Boost Similarity on. Takes save to **My AI Audio**. Free.
- **SSS narrator = CloneVoice COSEMAN AI, never ElevenLabs** (Marcos's rule, Nov 30 2026). ElevenLabs is fine for SFX, music or a second character voice, and on other channels.
- **Speed:** about **2.95 words per second**. Add narration plus every gap clip (title 5 s, Now Reading 7 s, subscribe 13 s, lip-syncs, typewriter cards 6–8 s, end card 10 s) and put the honest runtime on the episode card.
- **If it runs long against the script's own target:** propose cuts that keep the objections and nuance, get Marcos's OK, keep the long version. Never cut only to fit 10:00.
- **Takes:** split wherever a gap clip goes; ≤ 1,000 characters each (longer ones can hang CloneVoice).
- **Never use Marcos's open project tab.** Generate takes in a separate blank project. Set the textarea with the native value setter + input event, click Import Speech, wait until `.button-import` loses `data-loading` and `a.button-download-preview` changes.
- **Downloads:** never script several downloads in a row. Fetch each take's MP3 from `/api/library/get_media/4?categoryId=<My AI Audio id>` (files at `cdn-ny-b.videoexpress.ai/audio/<fileName>.mp3`), build the full narration (Web Audio + OfflineAudioContext → WAV) and a store-only ZIP in the page, trigger **one** download, unzip on the Mac and convert WAV→MP3. If Chrome blocks downloads, Marcos allows `https://app.videoexpress.ai` at chrome://settings/content/automaticDownloads.
- **Delivers:** takes `T01_…`, `S1E#_FULL_NARRATION_with_card_gaps.mp3` (silent gaps sized to each gap clip, 0.6 s breaths elsewhere), `S1E#_FULL_NARRATION_continuous.mp3`, `S1E#_FULL_NARRATION_cue_sheet.txt`.

### 2. Board clips with the Paper Press engine (cards.py / cards_e2.py)
- **Gap cards:** title (red serif with glitch), Now Reading bumper (typeset, never a cover copy), typewriter quote cards with citations, word swap, stat cards, comparison cards, end card ("Next: Episode N", two end-screen slots, Subscribe tape).
- **Over-narration clips:** ~5 s name cards; segments timed to the voice (red-struck lists, "They didn't teach you this," objection/answer boards, evidence boards).
- **Timing:** each take's pauses (silencedetect or in-page RMS at −35 dB, ≥0.18 s), sentence starts mapped to pause ends, every mark keyed to its word.
- **Before rendering:** contact sheet of stills; fix cut-off text, zoom and circles; **every text beat passes the v47 text-in-frame QC.**
- **Specs:** silent, 1920×1080, 30 fps, CRF 25–30 (< 25 MB), numbered `01_…`.

### 3. Images and generated clips: ChatGPT + VideoExpress
- **ChatGPT** makes opening frames, engraving cutouts, collage plates, identity sheets, portrait anchors, and route-A style matches from the v48 reference PNGs. Its approved scenes count; never re-prompt a scene it delivered.
- **Clips:** each ≤ 10 s, silent, one main action and one camera move; hero clips 8–10 s.
- **Claude's part:** shot list per take with cue-sheet timecodes; tag each shot by tool, STYLE and Image Type; ready-to-paste prompts in the v48 scene layout; v47 header at the top.
- **Prompt pack layout (Marcos's rule, Dec 1 2026):** scenes in narration order, numbered steps (buttons with the real Image Type, IMAGE code block, pick the better picture, VIDEO code block, preview/render/save with exact filename, one fix line). Top of the pack: where to work, common buttons, reference routes, hard lines, what Claude builds. In chat: one scene per message, wait for "next".
- **Shot manifest:** `SHOT_MANIFEST.csv` (shot ID, narration IN/OUT, exact words, style + Image Type, tool, filename, status). Filenames carry the shot ID and beat.
- **Keep ChatGPT in sync:** every locked rule becomes the next addendum (next is v49) saved in the prompts folder, and Marcos gets the paste text.

### 4. Folder, cue sheet, MAXONE
- **Episode folder** in Downloads `WBC_S1E#_<Title>`: `01_Script`, `02_Board_Cards`, `03_Narration_COSEMAN_AI`, `04_Engine`, `05_ChatGPT_Images`, `06_VideoExpress_Clips`, `README.md`.
- **Cue sheet:** time, what goes there, how it plays, file — in the folder and as a **Sheets artifact**.
- **In chat:** post clips and main narration files.
- **MAXONE:** episodes go to `/Volumes/maxone/34. Marcos Political and Religious Book Review Youtube Show/<Book title>/`; show-wide prompts, style references and stills live in `/Volumes/maxone/6. Coseman Buisness Ideas/Youtube Book To Documentary Series/Prompts and CGI & 3D v2 (Fern-Style) Stills/`. If MAXONE isn't connected, remind Marcos in one line.

### 4b. Thumbnail + YouTube upload package (every episode, unasked — v36)
- **Thumbnail in Clickly** (clickly.techyeti.com; Marcos signs in; ~4 credits each): Magic Thumbnails → Create New → Transcript = cold open → previous episode's thumbnail as style reference. Moody photoreal scene, one huge white headline word ending in "?", one red circle, optional red stamp. Then our badge top-left (navy box, gold bar, "SACRED, SECULAR & SOCIETY" gold Poppins Bold 27 px, "<SERIES> • EP N" white 20 px, 1280×720). Cover Clickly's copied EP label and check the number.
- **`S1E#_<Title>_YouTube_Package.md`** (S1E4 format) and **`S1E#_<Title>_subtitles_en.srt`**. Save in the episode folder and post in chat.

### 5. Assembly: Vintage Dossier is the default; VideoExpress hand assembly is the fallback
- **Default:** Claude assembles the whole episode in Dossier with build prompt v40 — narration, cards, every clip, lip-syncs, boards — any length. CGI v2 clips keep their soft hazy look.
- **Fallback (only if Marcos asks):** VideoExpress timeline, capped at 10:00; text clips on track 1 only.

### 6. Vintage Dossier engine (v30; default assembler since Dec 10 2026)
- **What it is:** a Remotion pack at `Downloads/VintageDossier-Pack` (copy on MAXONE `War Before Civilization/_Tools/`). Claude builds the whole episode and delivers the MP4.
- **Look:** a continuous archival desk with pinned prints, typewriter labels on redaction tape, red marks, strings, stamps, historical-border maps, a gliding camera, procedural SFX, every event on its spoken word.
- **Status:** reviewed and self-tested; first full-episode use is the next green-lit episode (S1E7 planned).
- **Routing:** Dossier assembles everything and builds maps/evidence/dates/documents/numbers; VideoExpress clips drop in as prints or full-frame inserts; ChatGPT only for what no photo exists of; Paper Press for cream cards.
- **SSS overrides:** COSEMAN AI narration + `script_spoken.txt`; lip-syncs in gaps with caption and AI use YES; living people = name/quote cards; real covers only; no 10-minute cap (8:00+); one red accent except map tints and the mannequin thread variant; DOSSIER DARK or DOSSIER CREAM.
- **Stages:** our script and audio first, then the asset list, collecting, building only after Marcos writes "start", revisions by timestamp.
- **Photos:** Commons, LoC, national archives at ≥ 1000 px; Depositphotos (Marcos's licensed account; check the match; Marcos downloads). Credits in every description, incl. "Borders: historical-basemaps by A. Ourednik (GPL-3.0). Borders are approximate."
- **Workspace fix:** add `--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell` (or newest) to every still/render.
- **Render:** ~0.2 s/frame on 2 cores (9 min ≈ 30–60 min; 15 min ≈ 50–100 min); `render_long.sh` is chunked and resumable.
- **QA/delivery:** stills + contact sheet every 2 s + v47 text QC; Marcos judges sound by ear; deliver to chat, `06_Final_Export` and MAXONE with `voiceover-trimmed.mp3` and credits. Keep `02-videos/_ledger.md` for variety, with a Style column and the Fern Finish setting per clip. Remotion is free for teams ≤ 3.

### 6b. Fern Finish: automatic on Fern-style clips only (Dec 10 2026)
Every time a VideoExpress clip in **Style 1 CGI v2, Style 2 Mannequin or Style 3 Glowing Route Map** goes into an episode, Claude runs `scripts/fern_finish.sh` on it **before** it goes into the Dossier. The finish adds bloom, tinted haze, a muted grade, a faint color fringe, a vignette and moving film grain: the fern "2018 cutscene" atmosphere. Marcos doesn't have to ask; it's part of assembly.

**Only these three styles. Never finish:** Style 4 VOX Field Notes, Paper Press or Dossier boards and cards, any on-screen text, lip-syncs, real photos and archival footage, clip-slot news clips, ChatGPT image families F1–F10, the 1920s Silent-Era treatment (it has its own grain), or MotionVid graphics.

**How Claude tells which clips are Fern style (in this order):**
1. **Filename tag.** Marcos names clips with the style first: `S1_CGI_`, `S2_MANN_`, `S3_MAP_`, `S4_VOX_` (for example `S1_CGI_B-04_interrogation.mp4`). Tags win.
2. **The ledger.** `02-videos/_ledger.md` has a Style column, and the Production Pack names each B-roll's style.
3. **Looking at it.** For an untagged clip, Claude checks a middle frame: smooth waxy stylized CG people with one lamp = Style 1; a faceless bone-white mannequin on black with one red accent = Style 2; an aged map with a glowing red route = Style 3.
4. **Not sure → ask Marcos** before finishing. Never guess.

**Settings per style:**
| Style | Command | Why |
|---|---|---|
| Style 1 CGI v2 | `fern_finish.sh <clip> <world> light` | The prompt already has haze and bloom; light keeps its soft look (no sharpening) |
| Style 2 Mannequin | `fern_finish.sh <clip> neutral light` | Neutral = no tint, no desaturation, so the bone-white and the one hot red stay true |
| Style 3 Glowing Route Map | `fern_finish.sh <clip> neutral medium` | Same red protection; the extra glow lifts the red route line |

**World for Style 1 follows the chapter color world:** `cold` (institutions, blue-grey), `amber` (home, lamplight), `night` (investigators, teal-black), `sepia` (old-time). If the episode doesn't say, use `cold`.

**Rules:**
- A whole folder at once: `fern_finish.sh 02-videos/S1_batch cold light`; finished copies land in `_fern/` and the originals are never changed.
- The script skips any file already ending in `_fern`, so a clip never gets finished twice.
- The Dossier uses the `_fern` copy; log "Fern Finish: style / world / strength" in the ledger next to the clip.
- In the QA contact sheet, check that the hot red is still hot and nothing went muddy. If a clip looks too soft, re-run it with `light` or drop the finish for that clip. Marcos's eye wins.
- Needs ffmpeg (installed in cloud sessions; `brew install ffmpeg` on the Mac). Free, runs locally, no credits.

### ChatGPT image families (locked Nov 29 2026)
Full recipes in `CHATGPT_MASTER_PROMPT_ADDENDUM_v25_STYLE_LIBRARY.txt`.

| Family | Look | Use for |
|---|---|---|
| **F1 RED SUN Archive, White-Paper** | Black engraved silhouette scholar before a scarlet disc, torn engraving panels, white paper, black/white/red | Thinker weighing two worlds |
| **F2 RED SUN Sepia Dossier** | Sepia halftone portrait + torn sepia prints over a red disc or torn red stripe | 20th-century scholars |
| **F3 Sepia Evidence Dossier** | Scholars + torn sepia photos linked by red thread on dark red washes | Fieldwork, linking evidence |
| **F4 Chromatic Mythic Cut-Paper** | Orange ground, cobalt/turquoise/yellow/red torn layers, engraved portrait + symbol | Philosophical conflict |
| **F5 Heritage Storybook Cutout** | Warm painted die-cut stickers on parchment, thought-cloud, ledger | Imagined vs counted |
| **F6 1920s Silent-Era Film** | Silver-gray print, grain, flicker, scratches, vignette | Human moments, rests |
| **F7 Engraving Cutout Asset** | Single steel-engraving figure cut out on white | Plates, board assets |
| **F8 Chalk Doodle** | White chalk figures on slate, one yellow symbol | Simple comparisons |
| **F9 Chalk Engraving Board** | Chalk-etched portraits, yellow check/X boxes, one red mark | Verdict beats |
| **F10 Newsprint Halftone Collage** (v29) | Halftone cutouts on aged newsprint, tape, stamps, red string, one deep red | Case-file beats |

- F1/F2/F3 + boards are the spine; F4, F5, F8/F9 are 2–5 shot accent sequences; F6 gives rest beats; at most two accent families per episode; no two episodes in a row lead with the same accent. The v48 VOX Field Notes style is spine-compatible.

### Motion toolkit (addendum v49, Dec 10 2026, from Marcos's "10 repos" video; licenses read from the repos)
- **USE** (all allow commercial use; they add to the locked styles, never replace them; keep one red and paper/archive looks): **Lemo Opuscar** (MIT code, films we make are ours; its docs are CC BY-NC so never republish them; never use the "Clawd" character; styles that match our looks: halftone-dossier, engraving, silent-film, newsreel, archive-lighttable, visual-investigation, map-explainer, data-physical, stained-glass, gilded-illumination, woodcut, dark-documentary); **Spark** (MIT, Gaussian splats; only CC0/CC BY scans, credited and labeled "3D scan"); **React Postprocessing** (MIT; bloom, vignette, grain, depth of field); **React Three Rapier** (MIT; physics for number beats, never bodies); **librosa** (ISC; snap cards and stamps to beats and word onsets).
- **SKIP:** LYGIA (Prosperity license, commercial use only a 30-day trial unless we sponsor), After Effects MCP, Opus video-prompt collections, Claude Animation Base (off-brand cartoon), Video ShotCraft (product promos), OpenMontage (AGPL-3.0, competing pipeline).
- Full text: `CHATGPT_MASTER_PROMPT_ADDENDUM_v49_MOTION_TOOLKIT.txt` in the prompts folder; the next addendum is v50.

### Tool features to use
- **VideoExpress All-Access** (one-time, no credits): free unlimited previews (render only keepers); First & Last Frame; camera angle per clip; Consistent Character (identity or style reference); Object removal and AI background editor; don't stretch clips past 10 s; TalkingPhotos backup for lip-syncs; 10:00 merged limit only matters for the fallback.
- **v32 upgrades:** retention beat every 20–30 s; CORE IDEA / SYMBOL / HEADLINE per shot, headlines in the engine; BUILD-THEN-LOCK collage motion; seamless paper transitions; quiet paper ASMR layer; image prompts name the empty side for text; re-record any cut-off take ending with " Okay." after it.
- **v33 upgrades:** real CC0 SFX from `zeke-documentary-skill/assets/sfx`; ducked Openverse music bed 18–22 dB under the voice; −14 LUFS, TP < −1.5 dBTP; honest photo tags ("AI illustration," "Reconstruction," "no known photograph"); cold-open line 1, twist ~60%, callback ending, phonetic respellings; stamps on ~1 line in 3; news rules only for news series.
- **Prompt shape:** core line (subject, one action, one camera move) + locked style block; change only the core line between shots.
- **MotionVid:** credits on every generation; quote first; cheapest model; one detailed prompt; only for motion the board engine can't do.
- **Vintage 2D inserts** for action beats with no photo, built in the board engine (implied action, no gore).

### Visual consistency
- **Anchor:** Paper Press (cream grid, black type, one red #d0312d for meaning, typewriter mono labels, bold serif names/years).
- **Prompts** keep one accent color; the 4 locked styles carry their own palettes; red stays for evidence marks.
- **Same person, same face:** identity sheet before a dead real person appears twice.
- **Hard lines:** no generated portraits of living people; never regenerate real covers/mastheads; name building nationality and shape; tribal people with dignity, region-accurate, violence implied; living/possibly living/private people only as censored halftone or face turned away; never a child's face; no gore.
- **Final narration line:** ≤ 12 words, one of five patterns. **Thumbnails:** readable at 200 px, one hero, ≤ 2 short labels, one red device; no text in generated video.

## Pipeline (per chapter, in order)

1. **Get the pages** (screenshots, PDF via `pdftotext -layout`, or EPUB; Apple Books can't be automated).
2. **Check the pages** for gaps and duplicates; flag missing pages right away.
3. **Take the notes** in the series' Notion page: names, roles, dates, places, quotes, scripture, numbers, video angles, the blind-spot grid.
4. **Find the angle** plus callbacks.
5. **Pick titles:** one main + two backups, question style, "Series Name, Part N."
6. **Set the length by narration words. No 10-minute cap; keep ≥ 8:00**, mid-roll markers after cliffhangers. Count words in code; honest runtime on the card. Never cut the nuance (objections, counterarguments, "she/he argues"). Don't pad. A very long chapter may become two episodes if it serves the story. Template: cold open → title → Now Reading → sections → subscribe mid-episode → They didn't teach you this (4) → Objections (2) → cliffhanger → end card. Plan 3–4 chapters per 10 min and ~25–30 images per 10 min.
7. **Episode doc:** one Claude Doc, tabs Script and Production Pack; outline first, fill one section per call.
8. **"They didn't teach you this"** before Objections, aimed at both sides.
9. **Three or four [CLIP SLOT]s** after "still happening today" lines.
10. **Fact-check** and list Fact flags. 10b. **Voice pass** (human-speak, audit only, approve first).
11. **Link and log** (previous end card, Notion bookmark, project log).
12. **Clip hunt** → Clip Bank. 12b. **Perfect Cuts** after recording; re-record flagged lines.
13. **Mine the endnotes.** 14. **Optional thinker debate.**

## Episode blueprint

| Beat | What it does |
| --- | --- |
| Cold open (0:00–2:30) | A real dated scene with a person, cliffhanger; hook image moving in the first 5 s |
| Title card | Serif chapter title (Paper Press) |
| Stakes | Why it matters now + "nobody connects" promise (clip slot 1) |
| Parts 1–8 | 2–4 min each, hook, lip-sync, card, re-hook every 60–90 s, look change at boundaries |
| The mirror | Earlier episodes side by side (clip slot 2) |
| They didn't teach you this | 3–4 surprises for both sides |
| Objections | Strongest other-side case as comment cards |
| Reframe and landing | "Don't picture X. Picture Y." (clip slot 3) |
| End card | Tease the next part |

## Script markup
- **[VIDEOEXPRESS]** + shot number + STYLE label (CGI v2 / Mannequin / Glowing Route Map / VOX Field Notes / other).
- **[VIDEOEXPRESS LIP-SYNC LS-#: Name]:** 4–10 s, "Dramatization. Words from their own writings."
- **[MOTIONVID…]:** on-screen words (Paper Press/Dossier first; MotionVid only for complex motion).
- **[CONTENT NOTE]** and **[CLIP SLOT N — "Theme"]** + **NARRATOR (after the clips):**.

## Quotes, paraphrases and on-screen sources (Nov 29 2026)
- Short quotes from the reviewed book are fine; always attributed; more time on our explanation than the quote. No post-1928 poems/lyrics (paraphrase).
- Every quote and every paraphrase of a famous line shows its source on screen, citing the **chapter**, not the page (pages only if Marcos sends his edition's copyright page).
- Direct quote card: quotes + name + book + chapter. Paraphrase: no quotes + small bottom-left tag at ~70% opacity; narrator signals "in other words"/"roughly".
- Every description lists the full edition and: *Quotes from the books are used for commentary and review. Some passages are paraphrased and marked on screen. All rights belong to the original authors and publishers.*
- Music is the real Content ID risk: royalty-free or licensed only. Quote cards follow the v47 text rules.

## Production Pack tab (seven sections)
Open with "Everything to paste into VideoExpress for [Series], Part N." + the v47 header.
0. **Picture timing map** first: 20–27 s blocks, 2–3 clips + one free filler or board beat each, seconds that cover the narration, `[PICTURE · block NN]` lines in the Script tab, totals checked in code, no block without a picture.
1. **Actor portraits:** long-dead figures only; living/private people get silhouettes, hands, typed quotes, or CGI v2 from behind.
2. **Lip-sync table** LS-1…: time, who, image prompt, timed video prompt, word-for-word sourced line.
3. **B-roll** B-1…: in the v48 scene layout with STYLE, REFERENCE and real Image Type; image first, then video; narration never typed into VideoExpress.
4. **Board/MotionVid prompts:** timestamp, template, exact text; never AI-written quotes or dates.
5. **YouTube package:** run the v27 SEO check (≥ 90 on `seo_check.py`): title 30–70 chars with the search phrase early; description with phrase + hook in the first 150 chars, ≥ 250 chars/100 words/5 sentences, links, SOURCE block, AI-dramatization line, 2–3 hashtags; chapters from the cue sheet (0:00 first, ≥ 3, ≥ 10 s each); 8–25 tags < 500 chars; pinned comment (question + tease); AI use YES, Education, playlist, end screen; real keyword data only. Deliver as the 10-part Publishing Pack below.
6. **Fact flags.**

## Voice pass (human-speak)
- Audit only, never a free rewrite; narration lines only (strip production cues). Claude passes on only fixes worth making; changes after Marcos approves or says "just do it."
- **Protected:** cold-open cliffhanger, re-hooks, end-card tease, "Don't picture X. Picture Y.", the question title and its answer, "They didn't teach you this" reveals, deliberate fragments, every quote/scripture/lip-sync/card text.
- **Fix:** padding words, unsourced "historians agree," reaction lines after stats, mechanical triplets, fake rhetorical questions, tidy recaps, em dashes and decorative bold.
- Check after: ~8th-grade level, length matches, changes logged. human-speak for scripts; anti-slop for descriptions/comments/promo; never both on one text.

## Narration cleanup (Perfect Cuts)
- Runs only in Claude Code on Marcos's computer (ffmpeg, local WhisperX ~3 GB). In the app, give him the Claude Code steps.
- Input: raw narration (export over black 16:9 if video-only). Intake: Exact script (narration lines only), MP4 yes, output next to the source.
- Re-record any line flagged as never delivered cleanly. Keep the cleaned narration, `6 CAPTIONS.srt`, and `3 REVIVE - cut decisions.csv`.
- Never run it on clip-slot footage, lip-syncs, or generated renders.
- Extras: `_remotion-launcher.mjs` preview; exporters (`export_fcp7.py`, `export_edl.py`, `export_srt.py`) only for outside-NLE assembly, run on the same computer, with `source_frames`/`source_duration` and correct `channels`.

## VideoExpress prompt craft

### Multi-shot format
- `Total duration 10s. Landscape 16:9.` (or a Continuity lock line for the locked styles), then timed SHOTs with distinct angles; something changes in every shot (an action, or light and shadow).
- **No hand-on-object mechanics** (tested twice, failed): show the RESULT as a static object and get motion from a slow push plus light change; add "Nothing in the room moves except the light and the shadow. No people visible, no hands."
- Same people, wardrobe, props and setting across cuts. Silent B-roll ends with the style line + "Silent footage for separately added narration. No dialogue, music, on-screen text, subtitles, captions, shot labels, logos or watermarks."

### Locks
- **Clothing:** never "period clothing"; name garment, cut, fabric, color, fastening, legwear, footwear, headwear; end with "Garment cut, fabric, colors, footwear, and accessories remain unchanged throughout the shot." Small groups.
- **Movement:** specific physical work; "Natural continuous body movement…"; never "stand nearby/watch/gather."
- **Equipment:** never "crane"; describe the period mechanism.
- **Architecture:** shape, columns/towers/arches, facade, materials, construction stage.
- **No metadata** (B-4, LS-2, filenames) in prompts.
- **Voice anchor** per lip-sync speaker, repeated word for word.

### Prompt Director rules
- **Image prompts:** subject → candid detail → environment → light → lens/grain → grade. No vague words (except inside locked style blocks). **Never a camera brand** (VideoExpress painted "ARRI" on 34 of 80 clips); end with "No text, letters, numbers, logos, captions or watermarks anywhere in the frame." Photoreal realism stack only for photoreal shots. ≤ 700 chars except locked style blocks. Close-up for recurring figures. Pick the better of two.
- **Video prompts:** how, not just what; agency (cords going slack is the one stylized exception); one camera move per beat; everything inside the shot; land the ending; "smooth motion, stable form, no morphing"; ≤ 10 s; lip-sync lines < ~100 chars; avoid glass, catches, spins, staggering; B-roll silent.
- **Every prompt gets:** the Image Type (real dropdown value) in the buttons step, the ruler time and narration line, and one "If it comes out wrong" fix.

### Producer-director: Claude picks the prompt type
Claude writes every prompt here; never paste scripts into VideoExpress's AI, a fresh ChatGPT or Gemini. Exception: Marcos's parallel ChatGPT director with the shared master prompt + addenda through v48 — treat its approved scenes as part of the plan.

**Routing per shot, in order:**
1. Real person/victim/event photo/building → archival only, slow push; never graphic photos.
2. Living person, private patient, enslaved person, child victim, the book's author → never portray: name card, typed quote, hands, empty chair/room (or Mannequin / CGI v2 from behind with no likeness).
3. Long-dead figure speaking their own words → portrait + lip-sync (Image Type Photorealistic (Cinematic) or Human).
4. Scene/place/object/mood → **Style 1 CGI v2** (modern human drama) · **Style 2 Mannequin** (ancient/mythic/tribal/groups/must-not-portray) · **Style 3 Glowing Route Map** (journeys/routes) · **Style 4 VOX Field Notes** (ideas/records/evidence) · other house looks.
5. Dream/vision → dream look, stylized silhouettes for spirits.
6. Words/numbers/dates/maps with labels → direct build (Paper Press/Dossier), never a video model.

**Pick what the tool can pull off:** objects, light, empty places, slow motion; avoid crowds, glass, catches, fights, staggering, hand-on-object, readable text.

**Approved tension pattern (Nov 25 2026):** a still interior with danger implied by light (barred cottage door, lantern line under the door, a shadow passing); "Nothing in the room moves except the light and the shadow. No people visible, no hands."

**Public-domain stand-ins need a real subject** (never a blank page; Marcos: "really bland").

**Quality gate:** locked block or ≤ 700-char image prompt; spoken lines < 100 chars with voice anchor; ≤ 10 s, one action + one camera move per beat, agency, clear end; no metadata; real Image Type + fix line; fact-checked lines.

**Cast bible:** Jung Actor 1 (1912: round wire glasses, dark mustache, three-piece suit, early forties); Jung Actor 1b (1930s–1961: heavier, grey hair, pipe, tweed); Jung voice anchor "a deep, resonant Swiss-German-accented baritone voice, measured and self-assured." Save recurring portraits; Consistent Character + Reference Photo.

**Character build:** anchor portrait (chest-up, straight on, neutral dark background, 85mm f1.8, window light, 2–3 exact identifying features) → character sheet → identity line repeated word for word.

**Lip-sync limits (Nov 29 2026):** at least 2 per episode; long-dead figures saying lines quoted in the book (or their own PD words, flagged); placed where the narration sets them up; never repeated by the narrator; real sourced words only; caption "Dramatization. Words from their own writings."; AI use YES; never lip-sync hateful or slur-adjacent lines (quote card instead). Every episode gets its own "Episode look:" line; no two in a row share one. Prefer short, vivid, verified lines; slurs never spoken.

### Realism playbook (photoreal shots only)
- Core: real lens, ONE named practical light, true texture, fine grain, one sign of use. Lens by shot: 85mm faces, 35mm rooms, 50mm overhead documents, macro detail.
- Practical light only, deep shadows; signs of use; real hands; close-up face details; absorbed, not posed.
- Shot types: detail, overhead flat lay, then-and-now pair (two clips), place first then person, candid B-roll.
- Fix list: too bright → practical light only; staged → signs of use; waxy skin → pores/asymmetry/catchlights; fake hands → knuckles/veins; backdrop → weathered surfaces + foreground blur; too clean at night → low-light noise; posed → absorbed; flat → single soft side light.
- Language: no "ultra/hyper-realistic," "8K" (outside locked blocks), "attractive"; no "or" choices; describe what you want; avoid mirrors; 16:9 except Shorts.
- Location cards (strip the old "ARRI Alexa" phrase before use): lamplight interior, gaslit street, institution by day, fields at dawn, church interior, dream lake.

### VideoExpress settings that help
- Portraits/keyframes and all 4 locked styles: Creative ON, image enhance OFF. Other B-roll batches: leave image enhance ticked (unticked hung for 6+ minutes once).
- Save recurring portraits with "Save Image"; use Consistent Character + Reference Photo (route B).
- Select one image result or Create Video stays disabled.
- Video: Advanced ON, video enhance OFF, Manual Length on (3–10 s), Video Only ON for B-roll; lip-sync with Video Only OFF and speech in the prompt.
- Click Create Video once; never resubmit for slowness.
- **Driving the dialog:** keep it open; set both prompts (left = image, right = video, by x position) via native setter, read back; Create Image via the find ref (scripted .click() may not fire); wait ~38 s for the image; Create Video; wait 8 s before the next clip.
- Renders take 2–4 min in parallel; free. My AI Videos → right-click → Add to Timeline (pilots/fallback only).
- **Audit before assembly:** captions = video prompts; match by SHOT 1 opening words; regenerate missing clips.
- **Check before you write:** look up the episode's locked prompt files and the library first; if a clip exists, hand Marcos search words and placement, not a prompt.
- **Library search API:** `https://app.videoexpress.ai/api/library/get_media/4?categoryId=<folderId>&page=1&start=0&limit=20&query=<words>&orderBy=id&orderDir=desc&filter=` (Part 1 My AI Videos = 395939); higher id = ARRI-cleaned redo. UI search: clear with X, then Enter.
- **Measuring stills vs a reference:** the CDN allows crossOrigin canvas loads for brightness/contrast/saturation/warmth/sharpness/shadow/highlight metrics.
- Public gallery sharing off; never click Share unless asked.

### In-app production rule (updated Dec 10 2026)
- **VideoExpress:** all generated clips and lip-syncs; timeline only for pilots/fallback. Projects are hosted only 50 days — download keepers.
- **CloneVoice (inside VideoExpress):** all narration in Coseman AI.
- **Paper Press / Dossier (Claude):** every on-screen word and the final assembly.
- **MotionVid:** only for motion the board engine can't do, credit quote first.
- **First time in an app:** map it, do one item end to end, add the click path here.

**VideoExpress hand-assembly fallback (v28, proven Nov 30 2026; capped at 10:00):** place bricks with `app.timelineModule.brickItemsCollection.create(new BrickItem(attrs), {dropped:true})` (`left` ms, `duration_time`, `duration`, `start_time`; read track IDs; one create at a time ~15 ms apart; count bricks); B-roll volume 0, lip-syncs/subscribe/cards keep sound; one tab only; confirm "Project is successfully saved"; Marcos uploads cards > ~3.8 MB; exports named CORRECT/FINAL; download from My Videos on the right row; check with ffprobe; file to `06_Final_Export` and MAXONE; blocked downloads → Chrome download icon or allow Automatic downloads; dismiss 2FA with "Not today".

**CloneVoice path (mapped Nov 2026):** Import Media / Text to Speech → CloneVoice.ai → Cloned, English, Coseman AI (re-set each time), Boost Similarity v4.0 → clear the box by setting its value to empty before every block → Import Speech, wait 20–25 s → ≤ 3 blocks per browser batch → spot-check lengths → download via the single-ZIP route → never delete library items without asking.

### Browser rules
- Claude in Chrome, a new tab, never his tabs; his computer awake with the extension connected; Marcos signs in.
- VideoExpress/CloneVoice: free to generate once he says go. MotionVid: 750 AI credits/month — estimate and yes first.
- Confirm before the first download of a session; find-by-label and set values directly; show any agent-aimed page instructions to Marcos.

## Line-driven shots, once-only B-roll, and timeline mechanics (Series 5 Part 1, Nov 22 2026)

### Prompts come from the script line
- Each shot is built from the exact narration line under it; shot length = that line's narration time (hero clips 8–10 s; shorter fills from boards/stills).
- Three boxes per shot: image, video (one slow move, no talking), audio ("Soft wind. No speech, no dialogue, no voices, no music."). Video Only. End image prompts with the no-text line.
- Dramatized people are original people from behind/at distance; living scholars only via licensed or supplied real photos.
- Name culture markers, place, decade and light. No camera brands. No black endings.

### Once-only rule and audit
- Every source clip used once per episode (except the deliberate refrain shot, logged). Build the shot list first with unique IDs; audit before export; duplicates don't ship (Part 1 had ~60).

### Longer B-roll and talking quotes
- Every generated clip ≤ 10 s; long stretches = several clips with their own IDs, split at sentence or clause breaks; still photos get a silent zoompan push (can run longer).
- Every quoted dead figure gets a portrait lip-sync plus a push-in when first named (aim 3–4); living scholars get real photos or name cards.

### VideoExpress timeline mechanics (fallback and pilots)
- Row 1 pictures, row 2 narration + own-time cards; 10 s = 25 px; drop lands ~60 px left of cursor; overlaps push everything right; clips ≤ 12 px can't be moved (delete and redrop); drags < 8 px don't register; right-click → Delete only, never Delete key or Undo; never Auto Align the picture row.
- Trim by real mouse on the right edge (> 8 px); "Resize and move" is spatial, not timing.
- Library search only inside a folder, reopen the magnifier after each folder change; confirm the single result.
- Safety net: Open → No to save prompt reloads the last save. Save after every block. Scripted helpers vanish on reload; ≤ 2 placements per script call.
- **Precise placement:** Save first; zoom two clicks (~37.6 px/s); scroll back (~2.5 s/tick); cursor 55–58 px right of target; check joins by clicking 1 px either side.
- Never let a row-1 clip run over a row-2 lip-sync. Hold a last frame via Save Last Frame (also how refrain stills are captured); images default to ~14 s, trim them.
- Folders: Audio, Default, Images, My AI Audio, My AI Images, My AI Videos, Videos.
- **Redesign** re-animates a good image: My AI Videos → double-click → Redesign → replace only the video prompt → re-tick Advanced Mode, Video Only and Manual Length (screenshot to confirm) → Create Video. Use it before writing a new prompt.

### Named styles: when Marcos says a style name, use exactly that recipe
Use the exact recipe; Image Type in the buttons step; never put a real creator's name in a generation prompt.

| Marcos says | Image Type | The look |
|---|---|---|
| **"CGI v2"**, "CGI (fern style)", "the CGI" | **3D** | Style 1 — 2018 console-game cutscene (v48 locked prompt). |
| **"Mannequin"**, "3D Sculpture (fern style)", "statue" | **3D** | Style 2 — faceless bone-white mannequin, black void, one red cord (thread variant on request). |
| **"Map"**, "glowing map", "red route" | **3D** | Style 3 — aged map on dark ground, glowing red route and circle. |
| **"VOX"**, "Field Notes", "the compass one" | **Other** | Style 4 — cream grid paper collage, halftone hero, torn header, red arrow/thread/stamp. |
| **"VOX" (engraving version, Nov 25)** | **Other** | Flat overhead engraving cutouts on cream paper, one red paper shape. |
| **"JOHNNY HARRIS"** | **Photorealistic (Cinematic)** | Photographed torn-paper collage with depth + one real red object. |
| **"RED SUN"** | **Other** | Flat poster collage: black silhouettes with white outline, halftone buildings, huge red sun, red splatters, cream paper. |
| **"MotionVid 3D Archival Color Paper Collage Style"** | **Other** | Hand-colored engraved collage on warm-white graph paper (real paper depth, never CGI). |
| **"1920s Silent-Era Film Treatment"** | **Photorealistic (Cinematic)** | Accurate reconstruction shot as a surviving silent-era print, artifacts for the whole clip. |
| **"Darion Dug Ditches Editorial Typography Style"** | Direct build | White page, engraving left, bold black text right, yellow highlight sweeps on spoken words. |
| **"CGI (fern style) v1"** / "the too-real one" | **3D** | First faced CG (Unreal Engine 5 cue) — accent only. |
| **"CGI v2.3"** | **3D** | Crisp Unreal Engine 4 fern-match recipe (v47) — alternate only. |

### RED SUN recipe (approved Nov 25 2026, Marcos: "WOW")
- Use for power, institutions, empire, propaganda. Settings: Image Type Other, Advanced ON, Length 5 s, Video Only ON, image enhance ticked.
- **Image:** "Flat graphic political-poster collage on cream textured paper: [people and what they hold/do] drawn as solid black silhouettes with a thin white outline, [building or object] shown as a black-and-white halftone photo cutout, one huge flat bright red sun disc [behind/rising behind it], a few red ink splatters at the corners, only black, cream and red, no gradients, no shading inside the silhouettes, bold high-contrast screen-printed poster look. No text, letters, numbers, logos, captions or watermarks anywhere in the frame."
- **Video:** "Total 5s. Flat graphic poster animation, cut-out stop-motion style, 12 frames per second jitter. Use the supplied image as the opening frame. SHOT 1 (0-5s): [the silhouettes], all facing the camera, [move] forward toward the camera, every [figure] walking forward in the direction he faces, while the huge red sun rises slowly behind [the building] and two new red ink splatters pop onto the paper at the corners; ends with [them] larger in frame under the risen sun. Nobody walks backwards. The silhouettes stay solid flat black shapes with thin white outlines, no faces, no shading; the halftone [building] stays completely intact and unchanged. Smooth motion, stable form, no morphing. Silent footage for separately added narration. No dialogue, music, on-screen text, captions, logos or watermarks."
- Motion must match the way figures face; name building nationality and shape (it drew the U.S. Capitol once); the sun barely moves, so let the figures carry the shot. Variants: red-sun institutional map collage; white-background battlefield engravings with crimson.

### JOHNNY HARRIS recipe (approved Nov 25 2026)
- **Image:** "Overhead photograph of a handmade paper collage on a sheet of cream textured paper: [torn-paper shape, e.g. a torn-paper map outline with the whole interior left as plain empty paper], [subjects] cut from old black-and-white engravings, visible paper thickness, raised torn white edges casting real soft shadows, one real [red object] lying on the paper as the only color in the frame, soft natural side light, 35mm lens, natural film look, fine grain. No text, letters, numbers, labels, logos, captions or watermarks anywhere in the frame."
- **Video:** "Total 5s. Stop-motion paper collage style, 12 frames per second jitter, overhead view. Use the supplied image as the opening frame. SHOT 1 (0-5s): [the real object or a cutout slides slowly to where the meaning is]; [if it passes over something: through its clear glass lens the paper underneath shows slightly magnified]. [Everything else, named one by one] stay completely intact and unchanged the whole time; nothing underneath [the object] disappears or changes shape. Ends with [final position]. Smooth motion, stable form, no morphing. Silent footage for separately added narration. No dialogue, music, on-screen text, captions, logos or watermarks."
- Always name what's underneath a moving object and say it stays intact. Printed maps on desks were rejected (fake labels, scrambled geography).

### VOX engraving collage (approved Nov 25 2026)
- Image Type **Other**, never 2D (2D went chibi). **Image:** "Overhead photograph of a stop-motion paper collage on a sheet of cream textured paper: [subject], cut from an old black-and-white engraving with fine cross-hatched linework and realistic adult proportions, torn white paper edges, soft drop shadows under every cutout, the only color in the frame is one deep red paper [circle or shape], wide empty cream paper around them, VOX explainer collage look. No text, letters, numbers, logos, captions or watermarks anywhere in the frame."
- **Video:** "Total 5s. VOX stop-motion paper collage style, 12 frames per second jitter, overhead view. Use the supplied image as the opening frame. SHOT 1 (0-5s): [one simple movement of flat cutouts]; ends on [the final arrangement]. Each cutout moves independently with stop-motion precision, flat on the paper, no figure stands up or comes to life. [What's underneath] stays completely intact and unchanged. Smooth motion, stable form, no morphing. Silent footage for separately added narration. No dialogue, music, on-screen text, captions, logos or watermarks."
- One hero ~70% of the weight, 2–3 supports; build-on assembly via First Frame, Last Frame (v29); check row 2 so lip-sync lines aren't double-covered; maps "outline only, the whole interior left as plain empty paper."

### MotionVid 3D Archival Color Paper Collage (approved Nov 26 2026)
- Image Type **Other**. Warm-white graph paper, one large torn historical scene of realistic antique engraved cutouts with muted visible hand coloring, paper thickness, torn edges, lifted corners, real shadows; the explicit no-anime/no-CGI list; camera moves only, never make engraved figures walk or talk.

### 1920s Silent-Era Film Treatment (approved Nov 26 2026)
- Image Type **Photorealistic (Cinematic)**. Accurate reconstruction of the real era photographed as a rediscovered 1920s silent print (silver-gray, grain, soft focus, vignette, flicker, scratches, dust); the video says the artifacts run the ENTIRE clip; the setting stays in its own era; never Chaplin imitation; no intertitles.

### PAPER PRESS EVIDENCE BOARD (approved Nov 29 2026, code-rendered)
- `S5_board_engine.py`: cream grid paper, one continuous camera, tilted cards with soft shadows, red #d0312d only for meaning (circles, strings, highlight swipe, one stamp, end title), black-tape mono labels, serif years/names, light grain.
- Rules: no fake period copy or quotes; citation card for every quote; racist lines as card text only; generic mastheads; real-person photos only from Marcos or PD; lip-sync slates; v47 text QC.
- Workflow: timing → beat list → stills contact sheet → chunked render → sound bed → duck and −14 LUFS → review cut + clean cut.

### Exact text and simple graphics
- Direct build first (HTML/CSS or Python, or in Dossier) for every quote/title/label/date/stat/list/timeline/chart/labeled map; MotionVid only for truly complex motion; VideoExpress never renders lettering.
- Real text, keyframes on narration timestamps, silent 1920×1080 30 fps H.264 + PNG preview; four-frame text QC before handing over.
- Credit honesty: direct builds cost zero MotionVid credits; quote MotionVid live or say "estimate unavailable."

### Changing style between scenes
- Change look at real turns in the argument; keep it through one continuous thought; consider CGI v2 or live action after two collage scenes; never one look > ~90 s.
- One style per scene, hard cut between scene files, new style named in the first sentence of the incoming prompt.

### Scene presentation format
- In chat: one scene per message (SCENE, narration position, buttons with Image Type, IMAGE, VIDEO, AUDIO = lay Marcos's narration under the silent clip, one fix). Full packs use the v48 scene layout.

### Director workflow with Marcos
- Decide, give the reason in one line, move ("you're the director, you choose, just don't mess up what we got").
- **Already made? Say so first,** in one plain line with search words; new prompts only for what truly needs generating, clearly separated.
- **One thing at a time;** rest of the plan in STATUS.md.
- Name the ruler time and narration words in every timeline reply.
- Never drive the timeline while Marcos edits it; Save before any edit Claude makes.
- Verify by scrubbing the preview, not thumbnails; row-2 bricks are DOM.
- Review uploads by frames (4×4 tile grid at 1.5 fps; scene filter 0.08); name flaws plainly; rebuild only broken stretches.
- Split 10 s prompts into two 5 s on request. Track position by his ruler, not old sheets. Old maps' still-zoom/slow-mo repeats break once-only; replace them.
- Log decisions in STATUS.md daily; write a ">>> PICK UP HERE <<<" block when the memory gauge runs red.
- Approve-and-move: check by frames, approve or name the flaw, Redesign first, new prompt second.
- **Honest side-by-sides:** same size, measured, percentage per shot with reasons; iterate or name the tool limit. But Marcos's eye wins: if he prefers a look that measures further from the reference (as with original CGI v2 over v2.3), lock his pick.

### Keeping Claude's usage low
- Think once, execute in small verified batches, lighter model for clicking.
- Put every lesson in this skill immediately. Goal: two episodes a week.
- Usage modes: C default, A if tight, never B.
- When the weekly limit is hit or the extension is off, hand Marcos a plain checklist.

## Production limits and safety (synced from ChatGPT v23)

### Packaging
- Book series: each chapter is one episode (or two if it serves the story), assembled in Dossier at the script's length — don't ask.
- One-off documentaries: ask once (one episode or multi-part) and keep the answer.
- Multi-part: each part has its own outline, manifest, export, audio range, runtime and continuity note; never reorder or cut narration to fit; combined cut checked at every boundary, continuous music bed, one opening and one closing.

### Clip manifest
- Transcript with timecodes first (Marcos's newest edit wins); table of Clip ID, IN/OUT, duration, exact words, visual beat, style + Image Type; one image + one video prompt per clip; coverage check, no clip > 10 s, every word covered; 16:9, Video Only for B-roll; no VideoExpress credit warnings; never claim approval before Marcos reviews.

### Lip-syncs of dead figures: our disclosed exception
- Real sourced words, on-screen caption, AI use YES. Never simulate someone describing their own death or violence done to them; never animate victims, enslaved people or minors; never fabricate speech or endorsement; never pass a generated clip off as archival; document photo rights (generate fresh if unclear). We minimize strike risk, never promise "no strikes."
- Pre-upload: identity and long-dead adult confirmed; respectful and sourced; caption on screen; image rights documented; AI use YES; post-upload flags handled through their own processes. Policy refs: support.google.com/youtube/answer/14328491, /17133929, /9783148, /2814000.

### Style library for "Episode look" (house styles + v48)
- Realistic: Photorealistic Historical Reconstruction (Photoreal; Human for lip-syncs); 1920s Silent-Era Film (Photoreal); Miniature Diorama (Other).
- **Locked v48:** CGI v2 (3D); Mannequin (3D); Glowing Route Map (3D); VOX Field Notes (Other).
- Editorial/evidence: Johnny Harris (Photoreal or Other); Investigative VOX (Other); Editorial Engraving Explainer with yellow highlights (Other); Fieldwork Archive Cut-Paper (Other); Split-Scene Comparative Collage (Other or Photoreal).
- Paper/motion/symbolic: MotionVid 3D Archival Color Paper (Other); Archival Cartographic Paper-Cut Diorama (Other); VOX Stop-Motion Paper (Other); Chalk Doodle (Other); Chromatic Mythic Cut-Paper (Other); Archival Newspaper Reveal (Other); RED SUN Original (Other); RED SUN White-Architecture (Other); Darion Static Typography (Other); Neon Thread Map Explainer (**2D, the only 2D style**).
- Rotate the main look so no two episodes in a row share one.

### Tone is separate from style
- Default: serious, investigative, evidence-led, restrained. Tones: Investigative, Sober, Tense, Dramatic, Reflective, Skeptical, Empathetic, Epic/Mythic (rarely), Revelatory, Dryly Wry (never at victims' expense). Tone shows through scale, movement, pacing, light and palette.
- Director's brief before metered generation when the style isn't set: AUDIO BEAT, TONE, STYLE, VISUAL PLAN. Never ask Marcos about camera moves, layout or wording.

### RED SUN ARCHIVE — WHITE-PAPER EDITION
- Clean natural white paper (not cream/parchment/sepia), textured deep-scarlet disc, black engraving, black engraved silhouettes, torn archival panels; optional scholar's desk; "clean natural white paper background" in both prompts; fixed disc, one controlled move, no morphing faces.

### Pre-delivery QC gate (every scene)
1. Honest runtime (no 10:00 cap; 8:00+). 2. Every clip ≤ 10 s; hero clips 8–10 s. 3. Exact narration IN/OUT, no missing words. 4. Style and tone match the beat. 5. **The Image Type is a real dropdown value and matches the style.** 6. One action + one camera move. 7. References used only for their stated purpose; covers and real photos never rewritten. 8. B-roll silent. 9. Clean ending frame. 10. Narration unchanged. 11. Text beats pass v47 QC.

## FlexClip (tested Nov 23 2026)
- Separate credit pool; quote model and cost, wait for yes. Text to Video and Image to Video have different models (DreamActor M2.0 is image-to-video only).
- Prices: Hailuo h3-lite 42 · Kling v4 Flash 100 · Veo 3.1 160 (4/6/8 s, true 1080p) · Hailuo 2.3 60 · Seedance 2.0 100 · Kling 2.6 100 · Kling 2.5 Turbo 75 · Kling 2.1 Master 150 · Ultra 50.
- Veo 3.1 for hero duplicate fixes; h3-lite only for background shots. Veo 3.1 also does real layered paper-diorama depth.
- **Exports are NOT silent:** strip with `ffmpeg -an`.
- **No AI video model renders legible text** — do not retest. Hybrid: text-free background + real text composited.
- Set textareas with the native setter; click by `find` ref; downloads land in Marcos's Downloads — newest by mtime.

## MotionVid Animora remix (tested Nov 23 2026)
- Same pool as MotionVid. Standard 18/4 s, Pro 19/4 s (~24/5 s, ~47–48/10 s, ~75/15 s), Ultra 56/4 s; 720p cap on Pro. Re-quote before spending.
- Video-reference remix fixes a duplicate by remixing the real repeated clip (cut from the export with ffmpeg; upload from `/mnt/user-data/uploads/`), asking for the same scene with a different action.
- Renders have baked-in audio — strip it.
- Textarea gotchas: a second textarea appears after attaching a reference; set the visible one (`offsetParent !== null`) with the native setter + input/change events, read it back, screenshot before Create; Ctrl+A/Delete is unreliable.
```js
const el = document.activeElement;
const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, 'value').set;
setter.call(el, fullPromptText);
el.dispatchEvent(new Event('input', { bubbles: true }));
el.dispatchEvent(new Event('change', { bubbles: true }));
```
- **Card "Remix" isn't cheap:** no pre-generation estimate; reuses the card's model; self-review loops escalate (one job 14.3 → 61.1+ credits). Tell Marcos: "could be as low as ~14–48 credits if it renders clean on the first pass, but has run past 60 on jobs that needed multiple self-corrections — MotionVid doesn't show a number before it starts, so I'll report the real cost as it climbs." Flag the second review cycle. Confirm the exact card with Marcos.
- **Size duration to the script need before generating** (a pre-set 15 s once wasted ~50 credits on a 5 s line); ~5 credits/s on Animora Pro.
- One longer render may hold two usable beats — split with ffmpeg at the hard cut, but never go longer just for that.
- Discover-template remix = style/concept remix; full scene description in the prompt; no text search in Discover — ask Marcos for the URL or a screenshot.
- **Templates → AI Video remix categories** (e.g. `ai-paper-characters`) are the cheap default MotionVid path; Video mode first. Avoid Motion Graphics and AI Director unless approved.
- Animora Pro max 15 s per generation; split longer segments; switch off "Keep audio."
- Click by element purpose (the wand icon isn't Create); stray shortcuts can navigate away — check the URL.

### Uploading a downloaded clip into VideoExpress (mapped Nov 23 2026)
1. Find newest files with `device_bash` (`ls -lt "$HOME/mnt/Downloads"/*.mp4 | head`); verify by frame.
2. `device_stage_files` to `/mnt/user-data/uploads/...`.
3. Script-click "Upload file" (creates the hidden input without a dialog), `find` the file input, `file_upload` the staged paths.
4. Rename descriptively in the Upload Media dialog.

### Timeline zoom/scroll is unreliable
- No fixed scroll-to-seconds ratio; drag the scrollbar in small steps and re-screenshot; zoom in from a visible target; re-scrub before reporting.

### Favorite MotionVid templates
- Create VOX style explainers (Video mode); Discover-template remix; free core kit (Documentary Quote, Stat Card Count-Up, Simple Line Lower Thirds, Versus Sticker Lists, Marker Cross-Out, Serif Chapter Title, Who Gets Rich Off the Poor). Avoid Motion Graphics and AI Director by default.

## MotionVid playbook
- **Production Bible:** https://claude.ai/artifact/9htjEjBU48u57pZBcwWmRR (256 templates, 20 categories) — search it before picking anything outside the proven lists. Claude Doc "MotionVid Playbook – Book Series" has links. Single graphics 15 s, 1920×1080.
- **Export:** MP4 only (never MOV/GIF), Browser (free) render, 1080p, 30 fps; pick MP4 first. Server-only templates: warn in one line. Cards render on black: full-screen cards go between clips; overlays are built with the clip under them.
- **Budget:** 750 AI credits/month (binding; refills on the 30th); 200 export minutes (not binding). One AI-chat build cost 715 credits for 20 s (real-footage answer, model 6 Fast, extra scenes, unwanted music/narration). **One hero collage card per week.** Everything else from Paper Press/Dossier or free templates.
- **Every AI-chat build prompt:** paper collage only, no real footage; exact scene count and seconds; silent; all text in the middle 80% and never cropped by moves; no invented codes, dates or measurements.
- **Check every card by frames** (shipped cut-off words and invented radiocarbon dates once). After each refill, a calibration run (4 scenes, 14 s, silent, model 5) recorded in STATUS.md.
- **Driving MotionVid:** Marcos signs in; open from Templates; **Duplicate first**; edit in Edit → scene → Content fields (never AI chat); duration slider (150 frames = 5 s); hide via Layers; plain dark backgrounds; list items ≤ ~24 chars; rename "WBC P1 - [card]"; past renders under Share / Export; track in the MotionVid Cards sheet.
- **Proven templates:** Simple Line Lower Thirds, Documentary Quote (objections too), Stat Card Count-Up ("vs." second value), Versus Sticker Lists, Marker Cross-Out, Who Gets Rich Off the Poor (server), Serif Chapter Title (server).
- **Core kit, figures/tables, maps, newspapers, workflows:** as in the Claude Doc; never let a workflow write facts; skip neon, glassmorphism, money rain, crypto, comic, pixel, cute lower thirds, SaaS dashboards, MotionVid's 3D mannequins (our VideoExpress Mannequin style is approved).

## Acrylic (formerly Yapper) (checked Nov 23 2026)
- Yapper_io MCP tools; separate pool (1,526 of 16,500 left on Nov 23 — check `acrylic_get_credits`). Always `acrylic_estimate_process` (dryRun) first, quote, wait for yes.
- For photoreal/cinematic B-roll needing a specific model, or stills; not for text graphics or simple photo push-ins.
- Prices (re-quote): Kling 4.0 (a 0-credit quote is unconfirmed — re-quote), Wan 3.0 8 s/1080p 210, Seedance 2.0 Fast 50 (soft), Seedance 2.5 980/10 s (avoid), Veo3 80/216 fixed 8 s, Nano Banana Pro 21.
- Low balance: no 20–30 s clips; short surgical shots only. Canvas, Image Extender and Recast aren't in the API — look in the app before using.

## Thinker debate (adapted from Roast Room, MIT)
1. Sourced brain per figure (ids S001…, worldview, core claims, era-meaning terms, verbatim lines < 45 words, weak points) in Notion.
2. One-line question with positions A/B/C.
3. Round 1 positions from their own lines; Round 2 answers to the strongest opposing argument; narrator chairs and lands the reframe.
4. Check every quote against the brains; unmatched = narrated paraphrase only.
5. Verbatim lines follow quote rules; connective dialogue stays with the narrator; label the segment a reconstruction. Living authors only as photo quote cards.

## Rules
- **Accuracy:** quotes from the book or a checked source; flag typos and show the correct fact; label legends; "as reported by" for secondhand quotes (no lip-sync); frame contested scholarship as the author's argument.
- **Fairness:** surprise both sides; strongest objections; credit criticism to the author; even narration, no mocking music; define provocative title terms the author's way first.
- **Sensitive content:** hateful lines as censored on-screen text only, never lip-synced; spotlight those who answered them; dignity for the oppressed; violence off screen; no reenactments of a living author's private trauma; monetization note on heavy episodes.
- **Living people:** never an AI likeness, voice or lip-sync (in CGI v2 only from behind/silhouette/props); sourced photo quote format; real footage figures (Malcolm X, Dr. King, Baldwin) get archival photos and typed quotes; never identify pseudonymous places/people; "charged," not "guilty," checked on publish day.
- **Private people and poems:** clinical subjects never portrayed, named beyond the pseudonym, or diagnosed on screen; poems 1–2 lines with credit.
- **Credits and clicks:** ask before spending credits (per batch); never click Create Video, Export or Share without permission; Marcos signs in; give the Notion link when saving progress.
- **Clips:** 10–30 s with commentary, full sentence, original source, quote-card backup, a left and a right voice every episode.

## Kaz pack enhancements (Dec 5 2026)
- **Visual-type labels:** VERIFIED ARCHIVAL MATERIAL (only with a known source) · AI RECONSTRUCTION (never passed off as evidence; no invented readable documents) · MAP / TIMELINE / DIAGRAM.
- **Honesty rules:** separate facts, disputed accounts and theories; allegations stay allegations; check "unsolved" status; don't assume ignored warnings would have worked; label real process vs model vs fictional example; never invent quotes, evidence, motives or witnesses; citations on screen not in narration; open inside a documented moment, never "In today's video"; for bonus videos give 20 checked ideas first.
- **Board beats:** REVEAL_PHOTO, DOC_FOCUS, YEAR_CARD, NAME_TAG, CONNECT, STAMP (1–2 per video), HIGHLIGHT_LINE, THESIS, NETWORK_REVEAL, COUNTER, TITLE_GLITCH. Holds 3–5 s early; marks land on the word in 8–15 frames (fern-style episodes hold longest at the climax). Surfaces: Map Board, Paper Press, Scrapbook Dossier, Chalk Case Board, Digital Coda — one red accent.
- **Vintage silent-film insert:** sepia, red only for route/targets/labels, animated on twos with boiling lines, film treatment, iris structure, white-flash impact, projector sound, "Dramatization," no one shown hurt.
- **Pacing devices:** black italic title cards every 2–4 min; statement cards at every "but"; sliding panel cards and label chips; name callouts on first appearance (name card only for living people); ≤ 4 words per label, ≤ 8 per shot; halftone headline hook; silhouette shots; optional corner HUD inside the safe area. Stills QC checklist; timing fallbacks (whisper → silencedetect → rate estimate, say when estimated).

## Reacts and the clip hunt
- Each chapter feeds the main episode (3–4 clip slots, 60–90 s), a 12–20 min Reacts companion, and 60 s Shorts.
- Hunt: 3–5 arguments → a news event from the last two years → left and right TikTok keywords → find and verify the original → Clip Bank.
- Short formula: 0–3 s cold line, 3–20 clip, 20–40 "In [year], [person] said the same thing," 40–55 twist, 55–60 "Full story: Part N."

## Silhouette documentary B-roll (living people)
- Photoreal "documentary photo of people" prompts render real faces. Use flat silhouette language ("NOT photoreal, no skin texture, no facial features…") with mood from color and light; "faceless shadow-puppet" or "paper-cutout silhouette" if it drifts. The Mannequin style is now the stronger faceless option. Check these clips' audio with volumedetect and strip if above ~−50 dB.

## VOX-style autonomous production system (reference, not yet run)
- `vox-style-video-workflow-system-prompt.md`: one GO from narration to export inside CloneVoice + VideoExpress. Useful mechanics: Image Type Other for collage; Advanced Mode reveals Manual Length and video enhance (off); four-part VOX image prompt (scene with exact labels, collage style block, palette law, closer); continuity-lock video prompts ending "Audio: silence, no generated speech"; **5 generations in progress max per account** (a 6th is silently dropped); identify assets by prompt text. SSS keeps COSEMAN AI and Dossier assembly.

## VideoExpress can do paper collage directly (confirmed Nov 23 2026)
- Prompt the paper-cutout look like normal B-roll; motion comes from the paper elements; exports carry a near-silent AAC stream (check with volumedetect; strip only if louder than ~−50 dB); verify clips by frames before replying.

## Growth and the receipts funnel
- "Comment RECEIPTS" → a checked Receipts Guide PDF per episode (email opt-in).
- Test problem-aware and solution-aware question titles.
- Shorts to YouTube Shorts and Facebook Reels first, then Instagram; TikTok for the clip hunt.
- ~8th-grade narration; simplify sentences, never history.
- Rejected: AI host persona, pain-agitation selling, invented social proof, income claims.

## YouTube publishing pack (SEO + AEO, locked Dec 4 2026)
`S#E#_<Title>_YouTube_Package.md` in `00_<SERIES>_FINALS/` (and `05_YouTube_Package/`), 10 parts: 0 header (keyword filename ending `-ep#.mp4`, thumbnail, our SRT) · 1 title (searchable question ≤ 70 chars, two A/B titles, why it wins) · 2 tagline · 3 description (question + hook, book/chapter summary with "Keeley argues," 5–6 "What you'll learn" bullets, "The short answer:", question-worded chapters from 0:00 checked against the final cut, GET THE BOOK with affiliate disclosure, series list with "(you're here)," comment question, subscribe line, SOURCE & CREDITS incl. AI voice and dramatization notes, exactly 3 hashtags; ~3,000–3,600 chars) · 4 keywords incl. 7–8 AEO questions · 5 tags < 500 chars · 6 pinned comment · 7 community poll · 8 four Shorts (≤ 60 s, #shorts) · 9 upload settings (Education, AI use YES, not for kids, playlist, mid-rolls, end screen, cards) · 10 48-hour follow-up (chapters showing, add searched questions, switch to title B if CTR < ~4%). Flag gaps honestly.
- **Schedule (Eastern):** long-form Sunday 10 a.m. (Tuesday 10 a.m. second slot), uploaded the night before as a Premiere; Shorts Friday 4–7 p.m., never within 4 h of long-form; roll out Sun/Tue; later use Analytics' audience times.
- **Community post:** text poll (emoji + hook, "New episode Sunday at 10 AM ET: <title>," lead-in question, 3 side-picking options) or image post; Marcos replies with the link after release.
- **Commentator pairs:** Lemon/Carlson, Reid/Beck, Phillip/Kelly, Martin/Tatum, Sanders-Townsend/Owens, Maher/Crowder, Przybyla/Shapiro, Talarico/Boebert, Knowles/Talarico.

## Studio-pack enhancements (Dec 5 2026)
- **Script moves:** precision over adjectives; open on a tiny detail vs huge consequence; rule out the expected; open a loop and promise the answer; plant callbacks; everyday comparisons; scale changes; questions as transitions (avoid "next," "now let's," "here's the twist"); no tangents in the final third; endings by callback, open question or irony line; one CTA after the first payoff; real dated documents only.
- **Evidence tags:** LEGEND (purple), EVIDENCE (green), HISTORIANS DISAGREE (ochre), RECONSTRUCTION (blue), small and timed to the words; honest image dating; "about" and ranges for ancient numbers; consistent BC/AD or BCE/CE.
- **Art and maps:** multiple crops of one hero image; a map for 3–5 s every time a place or route is named (correct historical snapshot, never faked); telestrator marks on real photos; hard light for grim moments; about a third real images; something changes every ~4 s.
- **Numbers and proof:** one number per beat with a human scale; ≤ 2 number shots in a row; first shot after a chapter card is a real image; ≤ 2 shots of one photo in a row; tags bottom-left, credits bottom-right, year badges top-left, all in the safe area; 1–2 source-clipping proof shots per chapter (real source, yellow marker on the spoken line, never invented); compare the recording to the script and cue on the words actually said.
- **Footage/photos:** free archive footage only (federal works, PD or "Use: Unrestricted"; never commercial newsreels, TV news, CCTV, other channels); search era + place; 2–5 clips of 3–8 s checked by frames; free-licence photos credited; no brand logos; never name an unconvicted suspect.
- **Music:** Music Studio original score option (cue sheet, A orchestral / B modern, −20 LUFS, ask before the ~350 MB install); final mix −14 LUFS, TP ≤ −1 dBTP, music 8–10 dB under the voice, SFX 20+ dB under; free sources with licence checks; never NC/ND, BBC SFX, commercial songs or other channels' music.
- **Shorts from finished episodes:** cut from the real MP4, never regenerate; retention-editor planning (strongest line first, 3–5 moments of 20–50 s); never splice misleading sentences; 9:16 subject-following crop, word-by-word lower-third captions, punch-ins, new picture every 2–3 s; blur private info; from-scratch Shorts 70–90 words with a looping last line, link in description, title < 60 chars with #shorts; Marcos approves before publishing.
- **Extra QC:** word timings on the final MP4 + whole-film contact sheet read against the words; fix and re-check; frames at every scene change; listen to the first 20 s; v47 text check at every text beat.

## Wayne evidence-board engine (OPTIONAL, Dec 5 2026)
- Not the house style ("our graphics prior look better"). Code-rendered board (`wdoc.py` + `scene.json`), word-cued marks, vintage street/sky/sea inserts, impact hits, auto SFX.
- Use only for what others can't do easily (exact map routes, vintage inserts, word-cued marks), re-skinned to Paper Press. Load `sss-wayne-board-engine` for commands.
- SSS overrides: no WAYNE branding; COSEMAN AI; `dossier` or `paper_press` theme; one red accent; real photos first; silhouettes or name cards for living people.
- Captions OFF unless Marcos asks (then word-by-word, 3 at a time, one accent color).
- Workflow: vo.mp3 + script.txt → timing → scene.json → lint → stills (contact sheet) → render → sound → finish → qc → small. Budget 30+ min per 9 min; mind disk space; lower or skip its synth bed under music.
- ChatGPT addendum v42 holds image rules for board pictures.

## Channel name and thumbnails
- Channel: **Sacred, Secular & Society**. Tagline: "Beyond the Divide. Beneath the Ideas." Pillars: Books • Beliefs • Power • Civilization. Segment: "They didn't teach you this." (Never "Untaught.")
- **Thumbnails (Dec 3 2026, v39):** Clickly AI (Magic Thumbnails → Transcript tab with the cold open → Faceless "KEEP GOING." layout → Write Own Title, never the Hook Engine → short art prompt; 4 credits each, ask first). Moody photoreal scene, one huge white 1–2 word hook left, one red circle or stamp; no living faces, gore or child faces.
- **Show tag in code:** top-left x 0–443 / y 26–119 at 1280×720; navy #0E1B26 ~92% panel with an 8 px gold #C8A96A left bar; "SACRED, SECULAR & SOCIETY" gold Poppins Bold ~29 px at x 31; "<SERIES> • EP #" white Poppins Bold ~18 px; inpaint Clickly's text. ChatGPT alternative: `SSS_THUMBNAIL_METHOD_ClicklyStyle_for_ChatGPT.md`. Save `WBC_S#E#_<Title>_THUMBNAIL.png` in `00_<SERIES>_FINALS/Thumbnails`.

## Working style
- Marcos often reviews on his phone: give doc links; tabs are under the Tabs menu on mobile.
- List review findings before changing finished scripts unless he says "just do it."
- Keep the Notion research page current after every chapter.
- MotionVid's custom connector may need reconnecting; without it or his computer linked, graphics are made by hand from the Production Pack.