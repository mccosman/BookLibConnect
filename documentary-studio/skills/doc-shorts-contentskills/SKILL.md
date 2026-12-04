---
name: doc-shorts-contentskills
description: Add-on to the book-to-documentary-series skill. Turns a finished book-documentary episode into vertical Shorts/Reels (and quick explainer clips) with the open-source ContentSkills video pipeline (github.com/blotato/contentskills), rendered locally at zero credits. Trigger on "make shorts from this episode", "episode shorts", "receipts short", "vertical cut", "ContentSkills", or any request to promote an episode on YouTube Shorts / Facebook Reels / Instagram.
---

# Documentary Shorts with ContentSkills

This skill plugs **ContentSkills** into the Book-to-Documentary Series system. It does **not** replace any part of the
main skill: the long-form episode (16:9, Paper Press boards, VideoExpress B-roll, the Vintage Dossier engine) stays
exactly as the main skill describes. ContentSkills adds one new lane: **vertical promo Shorts** built from an episode's
approved script and narration.

The main skill always wins where the two disagree (narrator, hard lines, sourcing, AI-use label).

## Where it fits in the episode pipeline

Run it **after** step 12b of the main pipeline (narration cleaned with Perfect Cuts), so every Short uses checked words
and the real COSEMAN AI voice.

| Main-skill step | ContentSkills adds |
| --- | --- |
| Script approved, fact flags cleared | Pick 2–3 Short candidates (below) |
| Narration recorded and cleaned | Cut each Short's narration from the clean take |
| Episode published | Render Shorts, post to YouTube Shorts + Facebook Reels first, then Instagram |
| Receipts Guide ready | Every Short ends on "Comment RECEIPTS" |

## 1. Pick the Shorts (2–3 per episode)

Pull from moments that already work as stand-alone hooks:

- **"They didn't teach you this"**: one surprise item each, 20–40 s.
- **The cold open**: the first 30–45 s, ending on the question.
- **One objection and its answer**: shows the show is fair.
- **A [CLIP SLOT] line**: "this is still happening today".

Each Short: one idea, 20–45 s, a hook in the first 2 s, the episode title as the last line, then the RECEIPTS CTA.
Use the narration words exactly as recorded; never rewrite a quote for a Short.

## 2. Voice: COSEMAN AI only for anything published

- Published Shorts use the **COSEMAN AI** take of those lines (CloneVoice.ai, as in the main skill). Never ElevenLabs.
- In ContentSkills set `"voice": {"provider": "recorded"}` and build the track from the take:
  `npm run voice <name> -- --from <path/to/COSEMAN_take.mp3>`
  It cuts the take per shot and gives word timings, so every card lands on its spoken word.
- The built-in free **Kokoro** voice is for **scratch drafts only** (timing tests, layout checks). Say so whenever a
  draft uses it.

## 3. Look: the `historical` theme, tuned to the house look

Use `"theme": "historical"` as the base. Its pieces already match the show's evidence beats:

| Show beat | ContentSkills piece (`historical`) |
| --- | --- |
| Quote + citation | `overlays/quote-strip` + `overlays/source-note` (citation on screen, every time) |
| Document / letter / newspaper | `overlays/document` (generic masthead, never a real outlet's logo) |
| Dates and sequences | `overlays/timeline`, `overlays/date-stamp` |
| Places, routes, borders | `overlays/map-route` |
| Name cards (incl. living people) | `overlays/name-plate` (name card only; no generated face) |
| Then / now connection | `overlays/then-now` |
| One stamp per video | `overlays/stamp` |
| Numbers | `overlays/counter`, `text/big-number` |
| Lists ("They didn't teach you this") | `overlays/list` |
| Episode title / end | `text/chapter`, `text/end-card` |

Keep the main skill's colour rule: **one red accent, only for meaning**. Paper Press red is `#d0312d`; the theme's
accent is `#a81e2d`. Close enough for promo cuts; if Marcos wants an exact match, build a `paper-press` theme in
`library/themes/` (cream grid paper, typewriter mono, bold serif) following `library/themes/BUILDING-A-THEME.md`.

## 4. Hard lines (from the main skill; check every candidate still)

- **No living person's generated face.** Name plates only.
- **No child's face**, in any style.
- **No fake quotes or fake period copy.** Every quote needs an on-screen citation.
- **Real book covers only**, never regenerated.
- **No gore.** Put the tension in objects, documents and places.
- **Reject library sample imagery.** Some ContentSkills pieces ship with a sample person's photo or face (for example
  `text/headline-slam`, `text/quote-card`, `text/end-card` without an `image`). Never use a candidate that shows a
  sample face. Pass your own approved image, or pick another piece.
- **AI use label:** set YouTube Studio's "AI use" to YES at upload, same as the episodes.

## 5. Build steps (shot storyboard)

```sh
cd ~/contentskills                       # wherever ContentSkills is installed
mkdir -p projects/<series>-e<N>-short<K>
# write projects/<name>/storyboard.json: one shot per spoken phrase (about 1-1.5 s), "lead": 0,
#   "theme": "historical", "voice": {"provider": "recorded"}, 2-3 candidates per shot
npm run check <name>
npm run voice <name> -- --from <COSEMAN take>
npm run stills <name>                    # open every still; reject sample faces, cut-off text
npm run sketch <name>                    # whole storyboard on one sheet
npm run link <name>                      # send Marcos the storyboard page; wait for approval
npm run approve <name> && npm run make <name>
```

The finished file is `projects/<name>/out/cut.mp4` (1080x1920, 30 fps, -14 LUFS, quality-checked).
Name it like the episode files: `S<series>E<ep>_SHORT<K>_<beat>.mp4` and add it to the episode's `SHOT_MANIFEST.csv`
with tool `ContentSkills`.

`documentary-studio/examples/human-brain/storyboard.json` is a working 5-shot example (tech theme, Kokoro scratch voice).

## 6. Posting

ContentSkills' `post-scheduler` skill publishes through Blotato. Platform order from the main skill: YouTube Shorts
and Facebook Reels first, then Instagram; TikTok mainly for the clip hunt. **Always confirm accounts, caption and time
with Marcos before anything is posted.** The caption carries the episode title, "Comment RECEIPTS for the source list",
and the credits line.

## 7. Not for the long-form episode

ContentSkills renders vertical 9:16. Its own docs say full 16:9 support is not built yet. Keep long-form episodes on
the Paper Press engine, the Vintage Dossier engine and VideoExpress, as the main skill says.

## Running it in a Claude cloud session

Two fixes were needed in the Claude Code cloud container (not on a Mac):

- Node's downloader ignores the session proxy: prefix commands that download with `NODE_USE_ENV_PROXY=1`
  (`npm run setup`, the first `npm run cut`/`transcribe`).
- The shader transitions need OpenGL and the container has no screen: run `make` under a virtual display,
  `xvfb-run -a -s "-screen 0 1280x1024x24" npm run make <name>`.
- The dashboard runs at `localhost:4600` inside the container, so it can't be opened from a phone; deliver the
  finished MP4 and stills in chat instead. On the Mac the dashboard works normally.

`documentary-studio/scripts/setup-contentskills.sh` installs ContentSkills with both fixes applied.
