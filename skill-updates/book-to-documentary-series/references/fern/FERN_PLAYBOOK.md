# FERN PLAYBOOK — Sacred, Secular & Society (STYLE 5, approved Dec 13 2026)

Read this whole file whenever Marcos says "Fern," "Fern style," "Fern clips," or "make N Fern clips."
Reference frames: `references/fern/frames/` (Fern's real 3D shots from "The Hunt for America's Smartest Killer" and "The Jewel Thieves Who Outsmarted the World"). Look at them before writing prompts.
Clip maker: `scripts/fern_clip.sh`.

---

## 1. "Make N Fern clips": do this every time

1. **Pick N beats** from the episode script, mixing them the way Fern does:
   - About 40% people (porcelain figures, usually from behind or over the shoulder)
   - About 40% object close-ups (the weapon, the artifact, the document, the hands)
   - About 20% places or the RED glow shot (figures glowing red on black)
2. **Write one image prompt per beat:** STYLE BLOCK + scene line + CLOSER (section 3). Give each beat a COLOR: teal, amber, red, blue or purple. **Mix them across a batch; never one color for all.** In 5 clips, use about 3–4 different colors. Red, blue and purple are accents for some clips, not every clip.
3. **Make the stills:**
   - **Figma image tool** (Claude makes them in chat; uses Figma AI credits).
   - **VideoExpress** (Marcos makes them): give the IMAGE prompt plus the VIDEO prompt (section 4).
4. **Pull the full-size image.** In a cloud session, figma.com downloads are blocked. Use get_screenshot with maxDimension 1536 and the base64 option, then copy the saved PNG from tool-results.
5. **Finish each still into a clip:** `scripts/fern_clip.sh <still.png> <S#E#_FERNnn_Name.mp4> <teal|amber|red|blue|purple|neutral> <push|drift|glide|still> 9`
6. **Deliver:**
   - each clip as its own MP4
   - one preview reel first (all clips back to back, 1280 px)
   - a side-by-side against Fern frames
   - never a zip

Marcos judges by eye. If he rejects a shot, log why in section 7.

## 2. The Fern look (the rules)

**People**
- Bright chalk-white porcelain skin, matte, with no skin color.
- Hair always natural and COLORED: brown, red, black or blond. The white-skin-against-colored-hair contrast is the signature.
- Faces almost blank: no eyelashes, makeup or glamour, and no cartoon dot eyes. Realistic adult proportions.
- When in doubt, turn the face away, show the figure from behind, or put the face in shadow.

**Lighting**
- Light only from things in the scene: lamps, fire, neon, windows, glowing glass cases.
- A bright rim light outlines every figure.
- Haze, fog or smoke in almost every shot, with a soft glow around every light.
- Mid-key: soft and readable, never crushed black.

**Color (the big one)**
- Soak each shot in ONE strong color, skin included:
  - **TEAL:** streets, labs, night, institutions, dawn.
  - **AMBER:** home, lamplight, wood rooms, gold, the past.
  - **RED on black:** the signature. Figures glowing pure red against black for danger, violence, the "who are they" reveal. Marcos: "Red is FIRE."
  - **BLUE:** deep night blue for cold, lonely, moonlit and night-raid shots.
  - **PURPLE:** violet for mystery, dreams, ritual, the uncanny, and tinted CCTV or archival footage.
  - Black-and-white with one red accent also works.
  - **Mix rule (Marcos, Dec 13 2026):** "put it all in for some clips, not all of them." Rotate the colors through a batch.
- Warm lamps and fire stay warm inside teal shots.

**Camera and lens**
- Low angles, wide lenses, over-the-shoulder, extreme close-ups of objects with blurry backgrounds.
- Heavy dark vignette, a slight color fringe at the edges, motion blur on fast moves.

**Pacing**
- The cold open cuts fast, about one shot every 0.5–1 s; the body slows down.
- Real footage (CCTV, archival) gets tinted to the same color so it feels like one world.

## 3. Image prompt (paste exactly; change only the scene line)

**STYLE BLOCK (start):**
"Stylized 3D CG animation still, real-time render, realistic adult proportions, not cartoon, not Pixar. Every person's skin is bright chalk-white like unpainted white plaster or a white porcelain mannequin, matte, no skin color, no pores, no blush, very simple smooth faces; their hair is natural and colored, which stands out strongly against the white skin. Soft mid-key cinematic lighting: light only from sources in the scene, cool teal air with warm orange practical light, bright rim light on every figure, soft haze and bloom, shallow depth of field. Scene: "

**SCENE LINE:**
- The place and era.
- Each person's hair color and clothes, and where they face (away, over the shoulder, from behind).
- One warm light source and one cool light source.
- The hero object in sharp focus.

**CLOSER (end):** " 16:9. No text, no logos, no watermarks."

**RED SHOT scene line (template):**
"pure black void; [three to five figures in dark suits / cloaks] standing in a loose line, lit only by a strong red light from the front and red rim light, everything red and black, no other color, soft red glow on the edges."

**Approved examples (S1E8, War Before Civilization):**
- **Lecture hall:** "a 1960s university lecture hall with polished dark wood tiered desks; a professor with silver-grey hair in a brown tweed jacket, white shirt and dark tie stands at a wooden lectern under a warm brass lamp, looking down at his notes; in the foreground two students seen from behind, a young man with short brown hair in a navy sweater and a young woman with copper-red hair in a low bun in a green cardigan."
- **Skull:** "a woman with rich dark chestnut-brown hair in a low bun, dark green work shirt, seen from behind over her shoulder, face turned away toward the table; cool teal light from glowing glass display cases, one warm orange desk lamp; in sharp focus an ancient human skull with a stone arrowhead lodged in the bone, trays of bone fragments, a soft brush."
- **Raid:** "a wooden palisade village on a low hill at dawn, one fire glowing behind the stakes; in the foreground four men (dark brown, black, copper red and sandy blond hair, no beards) in rough undyed wool cloaks crouch in tall wet grass seen from behind, each holding a short wooden spear."

## 4. VideoExpress (when Marcos makes them)

- **Buttons:** Image Type **3D** · Creative ON · image enhance OFF · Advanced ON · video enhance OFF · Video Only (No Sound) ON · 8–10 s.
- **VIDEO prompt template:** "Continuity lock: same white porcelain-skinned figures with the same colored hair, same set, same light. SHOT 1 (0-4s) [one slow camera move]. SHOT 2 (4-8s) [one small action, e.g. turns a page / sets down a brush / raises a hand]; haze drifts; light flickers softly; ends on a held frame. Audio: silence. Faces stay turned away. Stable form, no morphing."
- Then run `scripts/fern_clip.sh` on the clip's best frame, or apply the same grade to the whole clip.

## 5. Color settings (what fern_clip.sh does)

- **BASE:** glow from the highlights (blur 40, screen 40%).
- **SOAK:**
  - teal: red channel cut, green and blue kept, saturation 1.35
  - blue: red and green cut, blue kept
  - purple: green cut, red and blue kept
  - amber: blue cut
  - red: green and blue cut
- **KEEPWARM:** the original highlights are screened back at 60% so lamps and fire stay warm. Off for red.
- **TAIL:** blacks lifted slightly, a 2 px color fringe, a heavy vignette.
- **Motion:** slow zoom/pan plus a soft light flicker.
- Always work in RGB (format=gbrp). Blending in YUV turns everything purple.

## 6. Never

- Grey or white hair on young figures (reads as a mannequin).
- Glamour faces, eyelashes, makeup or cartoon eyes.
- Flat daylight, crushed black, or mixed muddy color.
- The face of a living person, a child or a victim (show rules still apply).
- Using this look on text boards, maps or lip-syncs.

## 7. Approval log

- **S1E8 v7 approved:** Myth Lecture (amber), Evidence Skull (teal, from behind), Dawn Raid (teal). The red treatment got "FIRE."
- **Rejected:**
  - v3 skull: face too detailed.
  - v4: grey hair. "They color the hair."
  - v3: too dark.
  - v2: too flat.
