#!/usr/bin/env bash
# Installs ContentSkills (github.com/blotato/contentskills) next to this repo and starts its dashboard.
# Usage: scripts/setup-contentskills.sh [install-dir]   (default: ~/contentskills)
set -euo pipefail
DIR="${1:-$HOME/contentskills}"

for tool in node ffmpeg uv git; do
  command -v "$tool" >/dev/null || { echo "Missing: $tool (Node 22+, FFmpeg and uv are required)"; exit 1; }
done
node -e 'process.exit(+process.versions.node.split(".")[0] >= 22 ? 0 : 1)' || { echo "Node 22 or newer is required"; exit 1; }

[ -d "$DIR/.git" ] || git clone --depth 1 https://github.com/blotato/contentskills "$DIR"
cd "$DIR"

# Behind a proxy (Claude cloud sessions), Node's fetch needs this to download the models.
export NODE_USE_ENV_PROXY=1
npm run setup

# Start the dashboard in the background and print its address.
(nohup npm run dashboard >/dev/null 2>&1 &)
sleep 3
npm run --silent link
echo
echo "Render tip for headless Linux: xvfb-run -a -s \"-screen 0 1280x1024x24\" npm run make <project>"
