#!/usr/bin/env bash
# dep: muvon/html-render
# type: dep
# description: html-render - renders HTML to PNG or JPEG at several platform sizes in headless Chromium, with layout checks; shipped with this tap, needs Node
# check: html-render
# https://github.com/muvon/octomind-tap

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# The renderer is the html-graphics skill's bundled script; linking it onto
# PATH makes it callable whether or not the skill is active in the session.
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../agents/designer/skills/html-graphics/scripts" && pwd)/render.mjs"
BIN_DIR="${HOME}/.local/bin"
LINK="${BIN_DIR}/html-render"

install_dep microsoft/playwright-chromium

[[ -f $SCRIPT ]] || die "html-render script not found: $SCRIPT"

# The script ships executable; chmod only if a checkout lost the bit (read-only mounts fail on chmod).
[[ -x $SCRIPT ]] || chmod +x "$SCRIPT"
mkdir -p "$BIN_DIR"
ln -sf "$SCRIPT" "$LINK"
export PATH="${BIN_DIR}:$PATH"

if ! pkg_check html-render; then
  die "html-render linked but not in PATH. Add ~/.local/bin to PATH."
fi

info "html-render installed: $LINK -> $SCRIPT"
