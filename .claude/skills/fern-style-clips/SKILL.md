---
name: fern-style-clips
description: Make Fern-style 3D documentary clips for Sacred, Secular & Society. Use when Marcos says "Fern", "Fern style", "make N Fern clips", or asks for clips like fern's Jewel Thieves / Unabomber videos.
---

# Fern Style Clips

When Marcos says "make N Fern clips" (or "Fern style"):

1. Read `skill-updates/book-to-documentary-series/references/fern/FERN_PLAYBOOK.md` in full and follow its section 1.
2. Look at the reference frames in `skill-updates/book-to-documentary-series/references/fern/frames/` before writing prompts.
3. Write each image prompt as STYLE BLOCK + scene line + CLOSER (playbook section 3). Give every beat a color: teal, amber, red, blue or purple, mixed across the batch (red-on-black is Marcos's favorite).
4. Make the stills with the Figma image tool. Pull the full size with get_screenshot (maxDimension 1536, base64) and copy the PNG from tool-results, because figma.com downloads are blocked in cloud sessions. Or hand Marcos the VideoExpress prompts from section 4.
5. Finish each still: `tools/fern_clip.sh <still.png> <S#E#_FERNnn_Name.mp4> <teal|amber|red|blue|purple|neutral> <push|drift|glide|still> 9`
6. Deliver every clip as its own MP4, with a preview reel first and a side-by-side against Fern frames. Never send a zip. Then log approvals and rejections in the playbook's section 7.
