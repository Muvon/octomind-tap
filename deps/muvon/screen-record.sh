#!/usr/bin/env bash
# dep: muvon/screen-record
# type: dep
# description: screen-record - scripted web-app demo recorder CLI; turns a Playwright scenario into an H.264 MP4 with cursor, chapter cards, zooms and a step timeline
# check: screen-record
# https://github.com/muvon/octomind-tap

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# The recorder is the video-screen-recording skill's bundled script; linking it
# onto PATH makes it callable whether or not the skill is active in the session.
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../agents/producer/skills/video-screen-recording/scripts" && pwd)/record.mjs"
BIN_DIR="${HOME}/.local/bin"
LINK="${BIN_DIR}/screen-record"

# Prerequisites: Playwright with Chromium, and ffmpeg for the H.264 encode
install_dep microsoft/playwright-chromium
install_dep ffmpeg/ffmpeg

# Fast path — already linked to this tap's script
if pkg_check screen-record && [[ "$(readlink "$LINK" 2>/dev/null)" == "$SCRIPT" ]]; then
  exit 0
fi

[[ -f $SCRIPT ]] || die "Recorder script not found: $SCRIPT"

# The script ships executable; chmod only if a checkout lost the bit (read-only mounts fail on chmod).
[[ -x $SCRIPT ]] || chmod +x "$SCRIPT"
mkdir -p "$BIN_DIR"
ln -sf "$SCRIPT" "$LINK"
export PATH="${BIN_DIR}:$PATH"

if ! pkg_check screen-record; then
  die "screen-record linked but not in PATH. Add ~/.local/bin to PATH."
fi

info "screen-record installed: $LINK -> $SCRIPT"
