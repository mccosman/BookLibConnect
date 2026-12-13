# Fern Style Notes (Marcos's approvals)

## Approved (S1E8, Dec 13 2026)
- FERN01 The Myth Lecture: approved.
- FERN03 The Dawn Raid: approved.

- v5 (all 3, sent for approval): Marcos's target is the Jewel Thieves look (refs 13, 14, 17): bright chalk-white porcelain skin AND natural colored hair (brown, red, black, blond). The white-skin vs colored-hair contrast is the signature. v4 grey hair was wrong ("they color the hair").

## Rejected
- FERN02 The Evidence Skull (v3): face had too many features (eyelashes, makeup-looking eyes, defined lips, pretty "game heroine" face). Not Fern enough.
  Rule: Fern faces are almost blank. Smooth pale porcelain, tiny simple eyes, a plain nose, a small flat mouth, no lashes, no makeup, no glamour. When in doubt, turn the face away, show it in profile from behind, or put it in shadow.

## Fern lighting techniques (never skip these)
1. Light only from sources in the scene (lamps, windows, fire, neon, glowing glass cases), never flat studio light.
2. Two-color split: cool teal/cyan air and shadows + warm orange from the practical lights.
3. Bright rim light outlining every figure so the white skin and colored hair pop off the background.
4. Haze or fog in almost every shot; light glows through it, with soft bloom on every lamp.
5. Mid-key: soft and readable, never crushed black (v3 was too dark).
6. One color world per shot (all teal street, all amber garage) or black-and-white with a single red accent.
7. Shallow focus with soft bokeh; the hero object or face is sharp, the rest melts away.
8. Camera: low angles, wide lenses, over-the-shoulder, extreme close-ups of objects.

## The Fern look (from the reference frames in this folder)
- People: bright white matte porcelain skin, one uniform tone, natural COLORED hair (brown, red, black, blond), very simple faces.
- Light: motivated practicals only; teal/cyan air with warm orange lamps; bright rim light on every figure; soft bloom.
- Haze in almost every shot (fog, smoke, dust); light glows through it.
- One color world per shot (all teal, all amber, or B&W with one red).
- Not always dark: mid-key and soft; never crushed black.
- Camera: low angles, wide lenses, extreme object close-ups, shallow focus.

## Fern grade (v6, applied after generation)
AI images come out too crisp and saturated. Fern's finish is softer: milky lifted blacks, ~30% less saturation, slight cool cyan cast, big soft glow from every light, a touch of softness. The exact ffmpeg filter is in tools/fern_grade_filter.txt (always work in RGB / format=gbrp, or the blend turns purple).

## From the Jewel Thieves screen recording (v7, Dec 13 2026) — frames in jewel_thieves_video/
1. Soak each shot in ONE strong color, skin included: teal, amber, red-on-black, even CCTV tinted purple. Not muted; drenched.
2. Heavy dark vignette on every frame.
3. More objects than people: hammer, ring bag, phone, suitcase wheels, photo frame, fingerprint tape, extreme close-ups with blurry backgrounds.
4. Lens feel: motion blur on fast moves, slight color fringe at the edges, soft focus falloff.
5. Fast cutting in openings: a new shot every 0.5–1 s.
6. Real footage is tinted to match the 3D world.
7. Recurring motif: figures glowing pure red on black.
Filters: tools/fern_grade_v7_filters.txt (BASE + TEAL or AMBER + TAIL).
