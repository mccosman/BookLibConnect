# FERN / ATRIUM 3D PLAYBOOK (STYLE 6): hand-built faced 3D scenes in Blender

Read this whole file whenever Marcos says "Fern 3D," "Atrium style," "Blender scenes," "the poly scenes," or "make the 3D scenes for this script."
Not the mannequins (STYLE 2) and not the porcelain AI clips (STYLE 5). This is real 3D: rigged human models with real faces and bodies, built and animated in Blender, the way fern and Atrium make the scenes that pull 10M views.

Sources studied (Dec 15 2026):
- fern, "The Hunt for the First Dark Web King" (full 24:38 file Marcos uploaded; it was named "Atrium_ Escape From Alcatraz.mp4" but it is the fern Silk Road episode). Frames: `frames/dwk_*.jpg`.
- Atrium, "The Genius Escape of Alcatraz Prison" (8 screenshots). Frames: `frames/alcatraz_*.jpg`.
- fern Jewel Thieves + Unabomber frames (see `../fern/`).
- The Blender tutorial (youtu.be/3uCHOa_ngaw) was uploaded and studied; it's section 4. Transcript in `transcripts/`.
- fern, "The Kids Who Hacked the CIA" (full 23:44 file plus transcript). Frames: `frames/cia_*.jpg`. Source of the living-people faceless rule.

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
- **From "Kids Who Hacked the CIA":**
  - The cold open can be a **dramatized scene with dialogue** (the prank call to the CIA director), then the reveal line: "If John Brennan hadn't been John Brennan, this might have looked like an ordinary prank call."
  - Then **"And this is their story."** and the title.
  - **Named chapters** ("Chapter 1: D3f4ult," "Chapter 2: Cracka") for each person's thread.
  - Real interview and podcast audio is cut in, credited ("This is from the podcast Darknet Diaries").
  - fern says when a source didn't answer ("We tried asking the university... They did not answer").
  - It ends by bringing the story to today, with a one-line sting: "Maybe they're even surveilling us."
- These map onto our blueprint: cold open → hook → parts → twist about 60–75% in → fates. Keep the SSS rules: both sides squirm, sourced quotes, no AI faces of living people.

## 4. The workflow: Claude builds real 3D in Blender with code (from the tutorial, Dec 15 2026)

The tutorial ("Claude + Blender Now Makes Ultra-Realistic 3D Films (Full Workflow)", 11:28, School by Luma) is in `transcripts/claude_blender_tutorial.txt`, with frames in `frames/tutorial_*.jpg`. It shows Claude driving Blender entirely through Python scripts, with no clicking. Five steps, plus our planning:

**0. Plan** (Opus):
- Run `scripts/fern_scene_plan.py` and confirm the 5–6 or 8–10 beats with Marcos.
- Give each shot one line: who, where, the action, the camera, the color.

**1. The scene: use the real thing** (Sonnet writes, Opus reviews):
- **RULE:** if a real version of something exists, use it. Never build it from cubes and cylinders (that's what makes 2005-video-game gray boxes).
- Pull real models, materials and skies from free libraries: BlenderKit, Poly Haven, ambientCG, Fab/Megascans.
- Every object at its real-world size in meters.
- Build the whole scene with a Python script. Never click around.
- Loop: script → render **one test frame** → look at it → fix. The tutorial's trench took 12 rebuilds; first tries had a floating shiny wall and sandbags that looked like mattresses.
- **TIP (saves hours):** never render the whole film first. Render one test frame per shot, fix those, then render everything.

**2. The character: a properly built model, then fix close-ups one by one:**
- Humans are the hardest part: "Your eyes forgive a fake rock, they never forgive a fake face."
- You can't build a believable human from simple shapes, and you can't save a bad model by adding detail.
- Start from a properly built, rigged character model: Character Creator, Daz Genesis via Diffeomorphic, MPFB2, MetaHuman where the license allows, or a good Sketchfab/BlenderKit character.
- Then fix one close-up at a time, each with a before/after render, before moving on:
  - eyes, lids, brows and lashes
  - sleeves (no balloon arms or black holes in fabric)
  - gear sitting on top of clothes (knee pads, straps)
  - hands actually gripping objects (fingers wrapped on the grip, a finger by the trigger)

**3. Animation: real motion, not AI-invented motion (the key insight):**
- Five AI text-to-motion tools failed over 90+ takes:
  - **Tools:** NVIDIA Kimodo, GenMM, NVIDIA ARDY, Tencent HY-Motion, and Cascadeur's AI.
  - **Failures:** a crouch became lying face-down forever, a squat that never got up, dancing, the rifle flying around, arms stretched "like a garden hose."
- **Use real motion capture from Mixamo** (free library recorded from real people).
- Claude retargets the clips onto the character and stitches them into one continuous take.
- Then Claude fixes the contacts: hands on objects, props in place (a rifle stock in the shoulder), feet planted on the ground, head turns.
- "AI is amazing at directing. It's still bad at inventing a human body from scratch. So let it direct real motion."

**4. The critic: a second Claude that only says NO** (run as a separate agent; see `CRITIC_AGENT.md`):
- It never fixes anything.
- After every animation version, it checks **every frame**, not a sample:
  - props through the body or head
  - body through walls
  - palm-to-grip distance
  - foot sliding
  - elbows bending the wrong way
  - one-frame explosions or pops
- It renders the worst frames and **looks at them**, because "a number that says fine can never be a picture that looks wrong."
- It gives a PASS/FAIL verdict. In the tutorial, humans rejected 24 versions and the critic rejected 12 more before anyone saw them.

**5. The look: make it feel shot on a real camera:**
- 3D renders are too clean, too sharp and too still. Add what a real film crew has:
  - a cinema lens and 24 fps
  - focus that follows the subject
  - haze in the air, film grain, motion blur on every fast move
  - **camera shake recorded from real handheld cameras** (not a fake noise shake)
- Effects (muzzle flash, explosions, fire) get the critic too. Early tries looked like a yellow blob of paint, a fireball cut off at the edges, and a dark rectangle in the smoke.
- **Color grade with code:** the raw film starts milky with no contrast. The tutorial graded in After Effects by script. We grade with `scripts/fern_clip.sh` (color soak, vignette, fringe) or in Resolve.

**6. Render and deliver:**
- Eevee on Marcos's Mac GPU (about 1–3 s per frame) for most shots; Cycles for hero close-ups.
- Cloud sessions have no GPU (Cycles about 36 s per frame at half size), so test frames only there.
- MP4s plus a reel plus a side-by-side against the fern/Atrium frames. Log each result in section 8.

**Where to run it:** best on Marcos's Mac, with Claude Code plus Blender there:
- his BlenderKit and Mixamo logins
- his GPU
- the files stay local

A cloud session can write and test the scripts (Blender is installable there), but it can't log into BlenderKit or Mixamo for him, so he downloads those files and uploads them.

**Upsell to ignore:** the tutorial's "School by Luma" paid community sells its prompts and agents. We don't need it: the method is fully written here.

### Living people: the faceless rule (from fern's own "Kids Who Hacked the CIA")

fern uses faceless white mannequins for every living real person in that episode (the teenage hackers, Snowden, Brennan), and shows the real faces only in archival photos and news footage. Our show rule says the same: **no 3D face for a living person, a minor or a victim.** Faced characters are for:
- long-dead historical figures
- anonymous or composite figures ("a guard," "a raider")

Living people get:
- the faceless mannequin (STYLE 2), or
- a figure seen from behind or in shadow, or
- their real archival photo with a source line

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
