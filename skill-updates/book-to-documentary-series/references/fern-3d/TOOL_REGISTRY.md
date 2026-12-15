# TOOL REGISTRY: Marcos's tools and the cheapest-best pick for each job

This list updates itself: follow the self-update rule in FERN_3D_PLAYBOOK.md section 7.
- **Verified** means Marcos has the tool or it was checked on the date shown.
- **check** means re-confirm the price or plan before relying on it. Prices change; never quote a "check" item as fact.

## Best pick per job (re-rank when the table below changes)

| Job | Best pick | Why | Backup |
|---|---|---|---|
| Real 3D scene props, materials, skies | BlenderKit (free tier) + Poly Haven | Free, real-scale, the tutorial's source | ambientCG, Fab/Megascans |
| Human character model | Character Creator / Daz Genesis (free base) / MPFB2 (free) | Properly built and rigged faces | Sketchfab CC-BY character, credited |
| Character motion | **Mixamo** (free) | Real mocap; the tutorial's key insight | Rokoko Video (phone video to mocap), CMU mocap (free) |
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
| BlenderKit | Free + paid models and materials inside Blender | Free tier + paid | check | check |
| Poly Haven | CC0 HDRIs, textures, models | Free | n/a (public) | check |
| ambientCG | CC0 materials | Free | n/a | check |
| Fab / Quixel Megascans | Scanned assets | Free tier changes; check | check | check |
| Sketchfab | Models; use only CC0/CC-BY, credit them | Free + paid | check | check |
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
