# Arch packaging for the wbx build

`libime-wbx` is a rebuild of libime whose main difference is the wbx (五笔)
table dictionary: `data/wbx-plus-*.tar.zst` is compiled in during the normal
build, so the installed `wbx.main.dict` carries the local word additions
(112517 entries instead of the upstream 99774).

The package is named `libime-wbx` rather than `libime` on purpose:

* `conflicts=('libime')` / `replaces=('libime')` make it mutually exclusive
  with the repo package, so the two can never be installed side by side.
* `provides=('libime')` keeps every consumer satisfied without patching them.
* The name carries no version tricks, so a future repo `1.1.19` upgrades
  normally instead of losing a version comparison against a local build.

## Building

The tree contains a git submodule, so fetch it before building:

```sh
git clone --recurse-submodules <this repo>
cd <this repo>/packaging/arch
makepkg -si
```

If you cloned without `--recurse-submodules`, `src/libime/core/kenlm` is left
empty and cmake fails with `No SOURCES given to target: kenlm`. Fetch it with:

```sh
git submodule update --init --recursive
```

The PKGBUILD checks for this up front and prints the command instead of the
raw cmake error.

Builds are reproducible: the same tree produces the same dictionaries and the
same `libIMECore.so.1.1.18`. The build asserts that `wbx.main.dict` comes out at
exactly 2198631 bytes, which catches the case where the upstream table tarball
overwrites the in-tree one.
