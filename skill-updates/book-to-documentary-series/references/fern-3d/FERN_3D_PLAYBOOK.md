# FERN / ATRIUM 3D PLAYBOOK (STYLE 6): hand-built faced 3D scenes in Blender

Read this whole file whenever Marcos says "Fern 3D," "Atrium style," "Blender scenes," "the poly scenes," or "make the 3D scenes for this script."
Not the mannequins (STYLE 2) and not the porcelain AI clips (STYLE 5). This is real 3D: rigged human models with real faces and bodies, built and animated in Blender, the way fern and Atrium make the scenes that pull 10M views.

Sources studied (Dec 15 2026):
- fern, "The Hunt for the First Dark Web King" (full 24:38 file Marcos uploaded; it was named "Atrium_ Escape From Alcatraz.mp4" but it is the fern Silk Road episode). Frames: `frames/dwk_*.jpg`.
- Atrium, "The Genius Escape of Alcatraz Prison" (8 screenshots). Frames: `frames/alcatraz_*.jpg`.
- fern Jewel Thieves + Unabomber frames (see `../fern/`).
- **Pending:** the Blender tutorial youtu.be/3uCHOa_ngaw. YouTube can't be opened from the cloud session, so Marcos needs to upload the video file. When it arrives, study it and add its exact workflow and tools to section 4 and TOOL_REGISTRY.md. Mark what came from it with "(tutorial)".

Proof it's hand-made: in Dark Web King, fern's art director says "our videos are animated by humans... I art directed this video and I made all the 3D scenes," with Blender on screen. The 3D is built by people in Blender (some studios use Unreal). The AI image tools are only for references and textures.

---

## 1. How many 3D scenes (Marcos's rule)

Run `scripts/fern_scene_plan.py <script.txt>` first. It times the script at 2.95 words per second and picks the most climactic passages.

| Episode length | Fern 3D scenes |
|---|---|
| Under 10 min | **5–6** |
| 10–15 min | **8–10** |
| Over 15 min | about 0.65 per minute, max 14 (ask Marcos) |

**Put them on the beats the viewer must feel:**
- the cold open
- the arrest, raid or attack
- the betrayal
- the reveal or twist (about 60–75% in)
- the final fate

Everything else stays on the house look: Dossier, Paper Press, the STYLE 1–5 clips, and motion-graphic diagrams.

The planner checked out on fern's own script. It picked the powder/SWAT cold open, the waterboarding, the "execute rather than torture" chat, the escape plans and the ending, which are the moments fern built in 3D.

## 2. The look (what the frames show)

**Characters**
- Real faced 3D humans with natural skin tones, not porcelain.
- Realistic proportions with a slight caricature: Curtis Green's round face, the bald agent's heavy brow.
- Game-character finish, like a 2018–2022 console game: detailed skin and pores in close-ups, sculpted hair.
- Each recurring person keeps one look and one outfit all episode ("42" hoodie, grey tee, police uniform).
- Expressive faces: fear, begging, smirks. The faces act, so most shots are 3/4 or close-up. Back views are only for anonymity.

**Environments**
- Near-photoreal sets built from scanned assets: suburban house, Marriott bathroom tiles, diner booth, brick loft, public library.
- Atrium leans outdoor and golden-hour: Alcatraz shore, wet sand, ocean.

**Lighting and color**
- One motivated color per scene:
  - red light splashed on brick for danger
  - green screen glow for the dark web
  - warm practical lamps
  - teal/blue night
- Atrium uses soft golden-hour haze with a bright sky.
- Dark grade with deep blacks, heavy vignette, and soft blurred, dreamy edges (Atrium's look is especially strong here).
- Light fog or volumetrics, shallow depth of field, a slight color fringe at the frame edge.

**Camera and shots**
- **Extreme close-ups:** mouth, eye with a tear, hands on scissors, a phone in hand.
- **Low angles; top-down** (the bathroom); **through doorways and over shoulders** with foreground blur.
- **Slow push-ins**, plus handheld-feel moves for action (the SWAT raid, the chase).
- **Wide hero shots** for scale: guards on the cliff, the chase on the beach.

**Animation**
- Simple, readable actions: walk, run, kneel, type, point a gun, beg, dunk a head.
- Mocap-style motion (Mixamo-like loops) plus a few hand-keyed close-ups.

**The other half of the video is motion graphics, not 3D.** fern alternates:
- 3D scenes
- dark-navy node diagrams with neon character icons, one color per person, kept all episode (Green = green, DPR = green hat, Force = red, Bridges = yellow, Gambaryan = blue)
- tilted typewriter chat logs, ID cards, and blurred, tilted website and news screenshots
- real headlines at the end (Guardian, DOJ, BBC)

The Dossier and Paper Press already cover that half. Add the color-per-character rule to the Dossier diagrams.

## 3. Script style (from the Dark Web King narration)

- **Cold open:** present tense, hyper-specific and a little absurd. "It's 11am. 47-year-old Curtis Green is washing down some powdered mini donuts with a bottle of Coke." Small odd details: two Chihuahuas, his wife's pink walking cane, a fake postman in jeans and sneakers.
- Short sentences. Tension builds through tiny actions ("He examines the package. Then he limps over the lawn to his trash can and simply throws it away."), then a sudden hard turn: "One cut is all it takes... At this exact moment, the unlocked front door flies off its hinges."
- **The "what he doesn't know" hook** right after the open: "What he doesn't know is that one of the agents who just busted down his front door will frame him..." It tells the ending in a twisted way, so you have to watch how it happens.
- The sponsor read comes about 4–5 min in, after the hook is set.
- The middle cross-cuts between characters with the same calm, wry voice ("The funny thing is...").
- The ending lists each person's fate with exact numbers and dates, then one last ironic twist (a pardon, a fresh theft).
- These map onto our blueprint: cold open → hook → parts → twist about 60–75% in → fates. Keep the SSS rules: both sides squirm, sourced quotes, no AI faces of living people.

## 4. The workflow (Blender)

**Every step says which Claude model to run (section 6).**

1. **Plan** (Opus): run `fern_scene_plan.py`, confirm the 5–6 or 8–10 beats with Marcos, and write a one-line shot for each (who, where, action, camera, color).
2. **Cast** (Sonnet): one recurring character sheet per person (age, build, hair, outfit, signature prop). Never a living person's real face (show rule); long-dead historical figures may be faced.
3. **Build characters.** Pick by cost from TOOL_REGISTRY.md:
   - **Free path:** MPFB2 (MakeHuman for Blender, CC0 base humans) for body and face shape, then texture and hair. Or Daz Studio free Genesis figures brought into Blender with the Diffeomorphic add-on.
   - **Face-from-photo path:** generate a reference face (Figma AI / VideoExpress / ChatGPT), then build the head from it with a photo-to-head tool (KeenTools FaceBuilder, Character Creator Headshot), or project the face texture onto the base head's UVs in Blender.
   - **Fast path for props and side characters:** image-to-3D (Meshy, Tripo, Hunyuan3D, Rodin) from a reference image.
4. **Rig and animate:** Mixamo (free auto-rig plus a big motion library) for walks, runs, kneels and typing. Rokoko Video (free tier) turns a phone video of Marcos acting a beat into mocap. Hand-key close-ups.
5. **Sets:** Poly Haven (CC0 HDRIs, textures, models), ambientCG (CC0 materials), BlenderKit (free tier), Fab/Megascans (check the current free tier), Sketchfab (CC0/CC-BY only, credit them).
6. **Light like fern** (`scripts/blender/fern_poly_scene.py` sets this up and imports the character):
   - one warm practical light, one cool fill, a strong rim light, and volume fog
   - a 35 mm lens, f/1.8 focus, a low camera and a slow push
7. **Render:** Eevee on Marcos's Mac GPU (about 1–3 s per frame) for most shots; Cycles for close-ups.
   - The cloud session has no GPU: Cycles CPU is about 36 s per frame at half size, so render on the Mac.
   - **Never deliver placeholder-figure renders.** The script's built-in figure is for rig testing only.
8. **Finish:** `scripts/fern_clip.sh` for the color soak, vignette and fringe; Atrium shots get a softer edge blur. Then into the Vintage Dossier at the planned timestamps.
9. **Deliver:** MP4s plus a reel plus a side-by-side against fern/Atrium frames. Log approvals in section 8.

## 5. Estimate first

Run `scripts/fern_estimate.py --scenes N --render-spf 2.5` and show Marcos the table before starting:
- Claude cost with routing vs. all-Opus
- render minutes
- hands-on minutes
- third-party credits

## 6. Which Claude model for which step (say the switch out loud)

Prices are USD per 1M tokens, input/output (from the claude-api skill, cached 2026-11-03): **Opus 5.5** $4/$20 · **Sonnet 5.5** $2/$10 · **Haiku 5.5** $0.10/$0.50. On a claude.ai plan there's no per-token bill, but usage limits drain in roughly the same proportions.

| Step | Model | Why |
|---|---|---|
| Reading the script, picking beats, story logic, fact-checks | **Opus 5.5** | Judgment errors cost a re-render |
| Character sheets, image prompts, Blender scene scripts, asset hunting | **Sonnet 5.5** (about half Opus's price) | Skilled but routine |
| Batch renders, ffmpeg grading, renaming, reels, logs, checklists | **Haiku 5.5** (about 40× cheaper than Opus) | Mechanical |
| A render or rig breaks twice | back to **Opus 5.5** | Debugging needs judgment |

At each switch point, tell Marcos the exact words: **"Switch to Sonnet now: type /model sonnet"**, or **"/model haiku"**, and then "/model opus" when needed. Never switch for him.

## 7. Self-update rule

When Marcos names a new tool, sends a tutorial, or a tool's price or plan changes:
1. Study it (an uploaded video gets frame-by-frame study; a site gets read).
2. Add or update its row in `TOOL_REGISTRY.md`: what it does, cost, license, verified yes/no, date.
3. Re-rank the cheapest-best choice for each job in the registry's "Best pick" table.
4. If it changes the workflow, edit section 4 here and note it in the changelog at the bottom of the registry.

Never list a capability or price as verified unless it was checked that day. Unverified stays marked "check."

## 8. Approval log

- (empty; log each scene: approved or rejected, and why)
