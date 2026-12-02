# Maintainer: local rebuild
#
# Local libime build. The distinguishing feature is the table dictionaries:
# data/wbx-plus-*.tar.zst ships in-tree and is compiled during the normal
# build, so the installed wbx.main.dict carries the local word additions.
# Everything else matches an unmodified libime release.
#
# The package is named libime-wbx so it can never be mistaken for the repo
# package and never competes with it on version numbers. conflicts/replaces
# make the two mutually exclusive; provides keeps fcitx5-chinese-addons happy
# without patching it.

pkgname=libime-wbx
pkgver=1.1.18
pkgrel=1
pkgdesc='A library to support generic input method implementation (local rebuild with the wbx word additions)'
arch=('x86_64')
url='https://github.com/fcitx/libime'
license=('LGPL')
depends=('fcitx5' 'boost-libs')
makedepends=('cmake' 'boost' 'extra-cmake-modules')
provides=("libime=${pkgver}")
conflicts=('libime')
replaces=('libime')
source=()
sha256sums=()

# The upstream table tarball carries its own wbx.txt. If that copy wins over
# the in-tree one the dict loses every local addition and comes out at 99774
# entries instead of 112517, so the build checks the exact byte size.
_wbx_size=2198631

# No tarball to fetch: build the checkout this PKGBUILD lives in.
_src="${startdir:-$PWD}"

build() {
  local _b="$startdir/pkgbuild-build"
  rm -rf "$_b"
  # kenlm embeds __FILE__ paths into exception strings, which strip cannot
  # remove. Map the source root away so the package carries no local paths.
  local _cflags="-ffile-prefix-map=$_src=."
  cmake -S "$_src" -B "$_b" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_C_FLAGS="$_cflags" \
    -DCMAKE_CXX_FLAGS="$_cflags"
  cmake --build "$_b" --parallel "$(nproc)"

  local got
  got=$(stat -c%s "$startdir/pkgbuild-build/data/wbx.main.dict")
  if (( got != _wbx_size )); then
    error "wbx.main.dict is $got bytes, expected $_wbx_size."
    error "The in-tree wbx table did not win over the upstream copy."
    return 1
  fi
  msg "wbx.main.dict OK ($got bytes)"
}

package() {
  DESTDIR="$pkgdir" cmake --install "$startdir/pkgbuild-build"
  find "$pkgdir" -name 'test*' -type f -exec rm -f {} +
}
