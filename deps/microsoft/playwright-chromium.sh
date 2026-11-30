#!/usr/bin/env bash
# dep: microsoft/playwright-chromium
# type: dep
# description: Playwright Chromium - Playwright 1.65.1 Node library and its browser in a private prefix; html-render and screen-record load it from there
# check: node
# https://playwright.dev

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Other deps reuse this prefix and pin; change both only together with them.
PLAYWRIGHT_VERSION="1.65.1"
PREFIX="${OCTOMIND_PLAYWRIGHT_DIR:-${HOME}/.local/share/octomind/playwright}"
PLAYWRIGHT_CLI="${PREFIX}/node_modules/playwright/cli.js"

installed_version() {
  node -p "require('${PREFIX}/node_modules/playwright/package.json').version" 2>/dev/null || true
}

# The package knows which Chromium revision it needs; ask it where that browser lives.
have_chromium() {
  node -e "
    const { chromium } = require('${PREFIX}/node_modules/playwright');
    process.exit(require('fs').existsSync(chromium.executablePath()) ? 0 : 1);
  " 2>/dev/null
}

# Root or passwordless sudo: Playwright may also install Chromium's system libraries (Linux).
can_install_system_deps() {
  [[ $OS == "linux" ]] || return 1
  [[ "$(id -u)" -eq 0 ]] && return 0
  pkg_check sudo && sudo -n true 2>/dev/null
}

if ! pkg_check node || ! pkg_check npm; then
  install_dep nodejs/node
fi

# Fast path — pinned package and its Chromium are present
if [[ "$(installed_version)" == "$PLAYWRIGHT_VERSION" ]] && have_chromium; then
  exit 0
fi

if [[ "$(installed_version)" != "$PLAYWRIGHT_VERSION" ]]; then
  info "Installing playwright@${PLAYWRIGHT_VERSION} into ${PREFIX}..."
  mkdir -p "$PREFIX"
  npm install --prefix "$PREFIX" --no-audit --no-fund --loglevel=error "playwright@${PLAYWRIGHT_VERSION}" >/dev/null ||
    die "npm install of playwright@${PLAYWRIGHT_VERSION} failed"
fi

if ! have_chromium; then
  info "Installing Playwright's Chromium..."
  if can_install_system_deps; then
    node "$PLAYWRIGHT_CLI" install --with-deps chromium >/dev/null ||
      die "Chromium install failed"
  else
    node "$PLAYWRIGHT_CLI" install chromium >/dev/null ||
      die "Chromium install failed"
    if [[ $OS == "linux" ]]; then
      warn "If rendering fails on missing libraries, run: sudo node $PLAYWRIGHT_CLI install-deps chromium"
    fi
  fi
fi

have_chromium || die "Chromium is still missing after install"

info "playwright@${PLAYWRIGHT_VERSION} with Chromium installed in ${PREFIX}"
