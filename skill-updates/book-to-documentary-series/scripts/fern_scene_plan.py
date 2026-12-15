"""Fern scene planner: read an episode script, estimate runtime, decide how many Fern poly 3D scenes, pick the beats.

Usage: python3 -I fern_scene_plan.py script.txt [--wps 2.95] [--count N]

Rules (Marcos, Dec 15 2026):
  runtime under 10 min  -> 5-6 Fern 3D scenes
  10-15 min             -> 8-10
  over 15 min           -> about 0.65 per minute (rounded), max 14
Scenes go on the most climactic / emotional beats, spread out so no two sit within ~45 s of each other.
Narration speed: 2.95 words per second (the show's measured take rate).
"""
import re, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument("script")
ap.add_argument("--wps", type=float, default=2.95)
ap.add_argument("--count", type=int, default=0)
a = ap.parse_args()

raw = open(a.script, encoding="utf-8", errors="ignore").read()
text = re.sub(r"\[[^\]]*\]", " ", raw)  # drop [VIDEOEXPRESS]/[MOTIONVID]/[CLIP SLOT] cues
words = text.split()
secs = len(words) / a.wps
mins = secs / 60

if a.count:
    lo = hi = a.count
elif mins < 10:
    lo, hi = 5, 6
elif mins <= 15:
    lo, hi = 8, 10
else:
    lo = hi = min(14, round(mins * 0.65))
target = hi if mins >= 7.5 and mins < 10 or mins > 12.5 else lo

HEAT = {
    3: r"massacre|kill|slaughter|murder|blood|burn|fire\b|raid|ambush|execut|warfare|skull|arrow|spear|dead\b|death|corpse|scream|betray|torture|waterboard|drown|swat|bursts?|gun|shot\b|shoot|explod|smash|chase|flee|escape|arrest|handcuff|hinges|struggl",
    2: r"secret|hidden|never told|nobody|truth|reveal|discover|found|evidence|proof|myth|lie|lied|wrong|shock|terrif|fear|attack|enemy|weapon",
    1: r"suddenly|imagine|picture|dark|night|dawn|alone|begs?|begging|terrif|afraid|panic|run\b|runs|ran\b|bursts|grabs|cut\b|powder",
}

sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) >= 4]
pos, scored = 0, []
for s in sents:
    t0 = pos / a.wps
    n = len(s.split())
    pos += n
    low = s.lower()
    score = sum(w * len(re.findall(p, low)) for w, p in HEAT.items())
    score += 1.5 * s.count("!") + (1 if "?" in s else 0)
    score -= 0.8 * len(re.findall(r"\$?\d[\d,.]*", s))  # numbers belong on graphics, not 3D scenes
    frac = t0 / max(secs, 1)
    if 0.55 <= frac <= 0.8:  # the show's twist lands ~60-75% in
        score *= 1.4
    if frac < 0.05:  # cold open hook
        score *= 1.3
    scored.append((score, t0, s))

scored = [(sum(x[0] for x in scored[i:i + 3]), scored[i][1], " ".join(x[2] for x in scored[i:i + 3])) for i in range(len(scored))]
picked, gap = [], max(45, secs / (target * 2.2))
for sc, t0, s in sorted(scored, key=lambda x: -x[0]):
    if sc <= 0:
        break
    if all(abs(t0 - p[1]) >= gap for p in picked):
        picked.append((sc, t0, s))
    if len(picked) == target:
        break
picked.sort(key=lambda x: x[1])

COLORS = ["red", "teal", "amber", "blue", "purple", "teal", "red", "amber", "blue", "purple", "teal", "red", "amber", "teal"]
print(f"Words: {len(words)}  |  Est. runtime: {int(mins)}:{int(secs % 60):02d}  |  Fern 3D scenes: {target} (range {lo}-{hi})")
print("Beat | at | heat | suggested color | line")
for i, (sc, t0, s) in enumerate(picked, 1):
    col = "red" if re.search(HEAT[3], s.lower()) and i % 2 else COLORS[i - 1]
    print(f"F{i:02d} | {int(t0 // 60)}:{int(t0 % 60):02d} | {sc:.1f} | {col} | {s[:140]}")
if len(picked) < target:
    print(f"NOTE: only {len(picked)} strong beats found; pick {target - len(picked)} more by hand from the script's turning points.")
