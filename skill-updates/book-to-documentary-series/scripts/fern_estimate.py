"""Fern 3D estimator: time + cost for N Fern poly scenes, with the Claude model to use at each step.

Usage: python3 -I fern_estimate.py --scenes 6 [--secs 9] [--render-spf 2.5] [--mode api|plan]

Claude prices (USD per 1M tokens, input/output; cached 2026-11-03; re-check with the claude-api skill):
  Opus 5.5   4.00 / 20.00   - judgment: picking beats, story, fixing broken Blender scripts
  Sonnet 5.5 2.00 / 10.00   - writing prompts + Blender scene scripts
  Haiku 5.5  0.10 /  0.50   - mechanical steps: file renames, ffmpeg/batch commands, checklists, logs
On a claude.ai plan there is no per-token bill; usage limits drain roughly in proportion to these prices,
so the same advice applies: Haiku stretches a plan ~40x further than Opus for mechanical work.
Render time per frame (render-spf): Mac Eevee GPU ~1-3 s at 1080p; cloud CPU Cycles here ~36 s at 960x540/48 samples.
Third-party credit costs (Meshy, Kling, Figma AI...) come from TOOL_REGISTRY.md and are shown as credits, not dollars.
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--scenes", type=int, required=True)
ap.add_argument("--secs", type=float, default=9)
ap.add_argument("--render-spf", type=float, default=2.5)
ap.add_argument("--mode", default="plan")
a = ap.parse_args()

PRICE = {"opus": (4.00, 20.00), "sonnet": (2.00, 10.00), "haiku": (0.10, 0.50)}
N = a.scenes
# (step, model, input tokens, output tokens, minutes of Marcos/hands-on time) - per episode or per scene
STEPS = [
    ("Read script, count scenes, pick climactic beats", "opus",   30000, 4000, 2, 1),
    ("Write image prompts (style block + scene line)",  "sonnet", 12000, 1500, 1, N),
    ("Asset hunt: models, HDRIs, props from registry",  "sonnet", 8000,  1200, 3, N),
    ("Write/adjust Blender scene script per shot",      "sonnet", 15000, 3000, 2, N),
    ("Test frame per shot, look, fix (about 3 loops)",   "sonnet", 10000, 1500, 2, N * 3),
    ("Critic agent: every-frame check + verdict",        "sonnet", 12000, 1000, 1, N * 2),
    ("Fix a broken render or rig (if needed)",          "opus",   20000, 3000, 5, max(1, N // 3)),
    ("Batch render + grade + name files + reel",        "haiku",  6000,  800,  1, N),
    ("Update approval log / registry",                  "haiku",  4000,  600,  1, 1),
]

frames = int(a.secs * 24) * N
render_min = frames * a.render_spf / 60
tot_cost = 0.0
print(f"FERN 3D ESTIMATE  |  {N} scenes x {a.secs:.0f} s  |  {frames} frames")
print(f"{'Step':52} {'Model':7} {'Calls':>5} {'Tokens':>9} {'API $':>7} {'Hands-on':>9}")
hands = 0
for name, m, tin, tout, mins, calls in STEPS:
    pi, po = PRICE[m]
    cost = calls * (tin * pi + tout * po) / 1e6
    tot_cost += cost
    hands += mins * calls
    print(f"{name:52} {m:7} {calls:>5} {calls*(tin+tout):>9,} {cost:>7.2f} {mins*calls:>6} min")
all_opus = sum(c * (ti * 4 + to * 20) / 1e6 for _, _, ti, to, _, c in STEPS)
print("-" * 95)
print(f"Claude total with routing: ${tot_cost:.2f}   (all on Opus 5.5: ${all_opus:.2f}  -> routing saves {100*(1-tot_cost/all_opus):.0f}%)")
print(f"Render time: ~{render_min:.0f} min at {a.render_spf} s/frame   |   Hands-on/assist time: ~{hands} min")
print("Third-party credits: image-to-3D ~1 model per new character (Meshy/Tripo/Hunyuan3D), images on Figma AI or")
print("VideoExpress (unlimited). Motion: Mixamo real mocap (free); never AI text-to-motion for bodies. HDRIs/props on Poly Haven / Quaternius / Kenney: free.")
print("SWITCH CUES: stay on Opus 5.5 for beats + debugging; say '/model sonnet' for prompts and scene scripts;")
print("say '/model haiku' for rendering, renaming, grading, reels and logs. Back to Opus if a render breaks twice.")
