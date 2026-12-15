# TOOL REGISTRY: Marcos's tools and the cheapest-best pick for each job

This list updates itself: follow the self-update rule in FERN_3D_PLAYBOOK.md section 7.
- **Verified** means Marcos has the tool or it was checked on the date shown.
- **check** means re-confirm the price or plan before relying on it. Prices change; never quote a "check" item as fact.

## Best pick per job (re-rank when the table below changes)

| Job | Best pick | Why | Backup |
|---|---|---|---|
| Real 3D scene props, materials, skies | BlenderKit/BlendKit free plan (Marcos has the add-on zip v3.21) + Poly Haven | Free, real-scale, the tutorial's source | ambientCG, Fab (non-UE-only free assets) |
| Historical artifacts (skulls, tools, weapons, fossils) | **Smithsonian 3D (CC0 Open Access)** | Real scanned museum objects, free | Sketchfab CC0 |
| Human character model | Sketchfab CC0/CC-BY or CGTrader Royalty-Free rigged human **≤ $25** | Realistic faced model at no or low cost | MPFB2 (free), Daz Genesis (free base) |
| Character motion | **Mixamo** (free) | Real mocap; the tutorial's key insight | Quaternius Universal Animation Library (CC0, verify), Rokoko Video, CMU mocap |
| Reference faces and looks | VideoExpress (unlimited) | Free for Marcos | Figma AI (credits), Kling (credits) |
| Props and side characters fast | Hunyuan3D / Tripo / Meshy (image-to-3D) | Minutes per prop | Sketchfab |
| Color grade | `scripts/fern_clip.sh` (free) | Already tuned to Fern | DaVinci Resolve (free) |
| Rendering | Blender Eevee on the Mac GPU | Fast | Cycles for close-ups |
| Text, maps, diagrams | Vintage Dossier / Paper Press | Our engines | MotionVid (750 credits/mo) |
| Narration | COSEMAN AI + Perfect Cuts | Existing pipeline | CloneVoice |

## All tools

| Tool | Does | Cost / plan | Marcos has it | Verified |
|---|---|---|---|---|
| Blender 4.x | 3D build, animate, render; scriptable with Python | Free | Yes (Mac); installable in cloud | 2026-12-15 |
| BlenderKit / BlendKit (same company, renamed; add-on 3.21 says "BlendKit Online Asset Library", GPL) | Free + paid models and materials inside Blender | Free plan + optional Full Plan (verify price). **Not** the $39 Skool | Yes (add-on zip) | add-on checked 2026-12-15 |
| Poly Haven | CC0 HDRIs, textures, models | Free | n/a (public) | check |
| Smithsonian 3D (3d.si.edu) | Scanned museum artifacts; many CC0 Open Access (check each badge) | Free | n/a | check |
| CGTrader | Free + paid models; use only the "Royalty Free" license, never "Editorial"; Marcos's cap is $25 | Free + paid | n/a | check |
| Quaternius (+ Universal Animation Library) | CC0 low-poly packs and animation clips (stylized, not the Fern look) | Free / pay what you want | n/a | check |
| Polyfork (AppSumo) | Unknown: page blocked from the cloud session | Lifetime deal (unknown) | No | **needs a screenshot** |
| ambientCG | CC0 materials | Free | n/a | check |
| Fab / Quixel Megascans | Scanned assets; skip anything marked "Unreal Engine only" | Some free, many paid | check | check |
| Sketchfab | Models incl. realistic humans; use only CC0/CC-BY (credit CC-BY in the description), never NonCommercial | Free + $5–25 store | n/a | check |
| Mixamo (Adobe) | Free auto-rig + mocap library | Free with an Adobe login | check | from tutorial 2026-12-15 |
| Rokoko Video | Phone video to mocap | Free tier | check | check |
| Character Creator 4 + Headshot | Faced humans, photo-to-head | Paid | check | check |
| Daz Studio + Diffeomorphic add-on | Free Genesis humans into Blender | Free (some assets paid) | check | check |
| MPFB2 (MakeHuman for Blender) | CC0 base humans | Free | check | check |
| KeenTools FaceBuilder | Head from photos | Paid (trial) | check | check |
| Hunyuan3D / Tripo / Meshy / Rodin | Image-to-3D models | Free tiers / credits | check | check |
| NVIDIA Kimodo, GenMM, NVIDIA ARDY, Tencent HY-Motion, Cascadeur AI | AI text-to-motion | — | — | **Don't use for bodies** (tutorial: 90+ failed takes) |
| VideoExpress | AI images and clips, lip-sync | Unlimited (owned) | Yes | 2026-12 |
| MotionVid | Motion graphics | 750 credits/mo | Yes | 2026-11 |
| Figma AI image | Images in chat | Figma AI credits | Yes | 2026-12-13 |
| Figma Weave | Video/image models | Credits; needs Figma link | Not linked | 2026-12-13 |
| Kling | Images and video | Credits | Connected | 2026-12-13 |
| Acrylic (Yapper) | Images, video, audio | Credits | Connected | 2026-12 |
| Depositphotos | Licensed stock, background remover (unlimited), 100 AI gens/mo | Subscription | Yes | 2026-12 |
| Vintage Dossier (Remotion) | Episode assembly, maps, evidence | Free (team ≤ 3) | Yes | 2026-12-10 |
| Gemini | Watches YouTube links | API key | Key rejected through the cloud proxy; upload files instead | 2026-12-15 |
| Shapecast | Unknown; site blocked from the cloud session | check | check | check |
| School by Luma | Paid community selling the tutorial's prompts | Paid | No | Not needed |

## Changelog
- 2026-12-15: Created from the Claude Blender tutorial, fern Dark Web King, fern Kids Who Hacked the CIA and Atrium screenshots. Mixamo set as the default motion source; AI text-to-motion marked "don't use for bodies."

## License rules for monetized YouTube (Marcos, Dec 15 2026)
- Allowed: CC0; CC-BY (credit the creator in the description); "Royalty Free" (CGTrader); BlenderKit's royalty-free assets.
- Never: NonCommercial (NC), Editorial, "Unreal Engine only," or a real living person's likeness.
- Spending cap: nothing over **$25** per asset. No subscriptions (no BlenderKit Full Plan, no $39 Skool).
- Log every downloaded asset (name, site, license, creator, link) in the episode's `assets_credits.md` and paste the CC-BY credits into the description.
- 2026-12-15: Added Smithsonian 3D, CGTrader, Quaternius UAL, Polyfork (unverified). Confirmed BlendKit = BlenderKit add-on. The sites were blocked from the cloud session, so prices and licenses are marked check/verify.
