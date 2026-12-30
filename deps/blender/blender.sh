#!/usr/bin/env bash
# dep: blender/blender
# type: dep
# description: Blender - open-source 3D suite run headless with blender --background --python; per-user install of the pinned release from download.blender.org
# check: blender --version
# https://www.blender.org

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Official builds from download.blender.org, pinned by version and SHA-256 (the
# values come from the .sha256 file published next to the release). Release 5.3
# ships macOS arm64, Linux x86_64 and Windows x64/arm64 builds only.
VERSION="5.3.1"
RELEASE_URL="https://download.blender.org/release/Blender5.3"
SHA_MACOS_ARM64="06033f8b57a87dc29cd93ad0046cb9b8aabfdcc7f03414bf31d652670da7288f"
SHA_LINUX_X64="32949925325bb85ee4273ea4c05841aa7abad81c5549c1543409f6824bc182fe"
SHA_WINDOWS_X64="7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005"
SHA_WINDOWS_ARM64="0519b2b280885396e6a509defa1262b43216243bc89a10c0b6c0c6959a61fbc2"

INSTALL_ROOT="$HOME/.local/share/octomind/blender/$VERSION"
BIN_DIR="$HOME/.local/bin"

# The Linux build loads X11, OpenGL and xkbcommon even with --background, and a server or
# container image often lacks them. Root on apt gets the system packages, everyone else
# the same libraries from conda-forge. EGL and Mesa let Workbench and EEVEE render with no
# GPU and no display; on apt, libgl1 brings Mesa.
APT_PACKAGES=(xz-utils libgl1 libice6 libsm6 libx11-6 libxext6 libxfixes3 libxi6 libxkbcommon0 libxrender1)
CONDA_LIBS=(libegl libgl libxkbcommon mesalib xorg-libice xorg-libsm xorg-libx11 xorg-libxext xorg-libxfixes xorg-libxi
  xorg-libxrender)
CONDA_LIBS_ROOT="$USER_PKG_ROOT/blender-libs"

export PATH="$BIN_DIR:$PATH"

# Fast path — a blender command is already on PATH
if pkg_check blender; then
  exit 0
fi

TMP_DIR=""
MOUNT_DIR=""

# Runs at exit, when the install functions' own variables are gone.
cleanup() {
  [[ -z $MOUNT_DIR ]] || hdiutil detach -quiet "$MOUNT_DIR" 2>/dev/null || true
  [[ -z $TMP_DIR ]] || rm -rf "$TMP_DIR"
}
trap cleanup EXIT

# download <file name> <sha256> <destination>
download() {
  pkg_check curl || die "curl not found. Install curl first, then re-run."
  info "Downloading $1 (about 350-400 MB)..."
  curl -fsSL --retry 3 -o "$3" "$RELEASE_URL/$1"
  [[ "$(sha256_of "$3")" == "$2" ]] || die "Blender download failed its checksum: $1"
}

# link_command <path to the Blender executable> [<directory with its shared libraries>]
# A wrapper script, as Homebrew's cask writes, so one code path serves every platform.
link_command() {
  mkdir -p "$BIN_DIR"
  {
    printf '#!/usr/bin/env bash\n'
    [[ $# -eq 1 ]] || printf 'export LD_LIBRARY_PATH="%s${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$2"
    printf 'exec "%s" "$@"\n' "$1"
  } >"$BIN_DIR/blender"
  chmod 755 "$BIN_DIR/blender"
}

install_macos() {
  local app="$HOME/Applications/Blender.app"
  [[ $IS_ARM64 == "1" ]] || die "Blender 5.x has no Intel Mac build. Install Blender 4.x manually: https://www.blender.org/download/previous-versions/"
  # A Blender.app the user already installed is used as it is.
  if [[ -x /Applications/Blender.app/Contents/MacOS/Blender ]]; then
    link_command /Applications/Blender.app/Contents/MacOS/Blender
    return
  fi
  TMP_DIR="$(mktemp -d)"
  download "blender-$VERSION-macos-arm64.dmg" "$SHA_MACOS_ARM64" "$TMP_DIR/blender.dmg"
  # Mounted read-only inside the temp dir: no root, no Finder window.
  MOUNT_DIR="$TMP_DIR/mount"
  mkdir -p "$MOUNT_DIR"
  hdiutil attach -nobrowse -readonly -quiet -mountpoint "$MOUNT_DIR" "$TMP_DIR/blender.dmg" ||
    die "could not mount the Blender disk image"
  mkdir -p "$HOME/Applications"
  rm -rf "$app"
  ditto "$MOUNT_DIR/Blender.app" "$app"
  link_command "$app/Contents/MacOS/Blender"
}

install_linux() {
  [[ $IS_X86_64 == "1" ]] || die "Blender 5.x has no Linux arm64 build. Install Blender from your distribution or https://www.blender.org/download/"
  pkg_check tar || die "tar not found. Install tar, then re-run."
  if is_root && [[ $PKG_MANAGER == "apt" ]]; then
    as_root apt-get install -y "${APT_PACKAGES[@]}"
  fi
  pkg_check xz || user_install xz xz -- xz
  TMP_DIR="$(mktemp -d)"
  download "blender-$VERSION-linux-x64.tar.xz" "$SHA_LINUX_X64" "$TMP_DIR/blender.tar.xz"
  rm -rf "$INSTALL_ROOT"
  mkdir -p "$INSTALL_ROOT"
  tar -xJf "$TMP_DIR/blender.tar.xz" -C "$INSTALL_ROOT" --strip-components=1
  if [[ "$(ldd "$INSTALL_ROOT/blender")" == *"not found"* ]]; then
    user_packages blender-libs "${CONDA_LIBS[@]}"
    link_command "$INSTALL_ROOT/blender" "$CONDA_LIBS_ROOT/lib"
  else
    link_command "$INSTALL_ROOT/blender"
  fi
}

install_windows() {
  local arch sha exe
  if [[ $IS_ARM64 == "1" ]]; then
    arch="arm64"
    sha="$SHA_WINDOWS_ARM64"
  else
    arch="x64"
    sha="$SHA_WINDOWS_X64"
  fi
  TMP_DIR="$(mktemp -d)"
  download "blender-$VERSION-windows-$arch.zip" "$sha" "$TMP_DIR/blender.zip"
  extract_zip "$TMP_DIR/blender.zip" "$TMP_DIR/unpacked"
  exe="$(find "$TMP_DIR/unpacked" -type f -name blender.exe -print -quit)"
  [[ -n $exe ]] || die "blender.exe not found in the Blender archive"
  rm -rf "$INSTALL_ROOT"
  mkdir -p "$INSTALL_ROOT"
  cp -R "$(dirname "$exe")/." "$INSTALL_ROOT/"
  link_command "$INSTALL_ROOT/blender.exe"
}

info "blender not found — installing $VERSION for this user (no root needed)..."
case "$OS" in
  macos) install_macos ;;
  linux) install_linux ;;
  windows) install_windows ;;
esac

pkg_check blender || die "blender installed but not in PATH. Add $BIN_DIR to PATH."
blender --version >/dev/null 2>&1 ||
  die "blender was installed but does not start. On Linux, a missing shared library is the usual cause: run ldd on the blender binary under $INSTALL_ROOT to see which."
info "blender $VERSION installed successfully."
