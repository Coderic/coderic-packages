#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TOP="$ROOT/rpm"
OUT="${COMPOSE_DIR:-/var/tmp/coderic-packages-compose}/rpms"
LOGOS_SRC="$ROOT/rpm/SOURCES/coderic-logos"
mkdir -p "$TOP"/{BUILD,BUILDROOT,RPMS,SRPMS,SOURCES} "$OUT"
rm -rf "$OUT"/* "$TOP/RPMS"/*
cp -a "$ROOT/rpm/SOURCES/coderic-release/os-release" "$TOP/SOURCES/os-release"
cp -a "$ROOT/rpm/SOURCES/coderic-repos/coderic.repo" "$TOP/SOURCES/coderic.repo"
cp -a "$LOGOS_SRC/mock/wallpaper.svg" "$TOP/SOURCES/wallpaper.svg"
cp -a "$LOGOS_SRC/mock/wallpaper.png" "$TOP/SOURCES/wallpaper.png"
cp -a "$LOGOS_SRC/mock/logo-gdm.svg" "$TOP/SOURCES/logo-gdm.svg"
cp -a "$LOGOS_SRC/mock/logo-gdm.png" "$TOP/SOURCES/logo-gdm.png"
cp -a "$LOGOS_SRC/mock/logo-login.svg" "$TOP/SOURCES/logo-login.svg"
cp -a "$LOGOS_SRC/mock/logo-login.png" "$TOP/SOURCES/logo-login.png"
cp -a "$LOGOS_SRC/mock/logo-grub.png" "$TOP/SOURCES/logo-grub.png"
cp -a "$LOGOS_SRC/gnome-background-properties/codericos.xml" "$TOP/SOURCES/codericos.xml"
cp -a "$LOGOS_SRC/grub-theme/theme.txt" "$TOP/SOURCES/theme.txt"
cp -a "$LOGOS_SRC/zz60-codericos-background.gschema.override" \
  "$TOP/SOURCES/zz60-codericos-background.gschema.override"
# Derivados para rutas de GDM / Plymouth (tamaños del consumidor del SO base).
magick "$LOGOS_SRC/mock/logo-gdm.png" -resize 160x160 \
  "$TOP/SOURCES/plymouth-watermark.png"
magick "$LOGOS_SRC/mock/logo-gdm.png" -resize 149x149 \
  "$TOP/SOURCES/system-gdm-logo.png"
magick "$LOGOS_SRC/mock/logo-login.png" -resize 252x252 \
  "$TOP/SOURCES/system-logo-white.png"
magick "$LOGOS_SRC/mock/logo-gdm.png" -resize 146x145 \
  "$TOP/SOURCES/charge-throbber.png"
magick "$LOGOS_SRC/mock/logo-gdm.png" -resize 32x32 \
  "$TOP/SOURCES/charge-progress.png"
rpmbuild -ba \
  --define "_topdir $TOP" \
  "$TOP/SPECS/coderic-release.spec"
rpmbuild -ba \
  --define "_topdir $TOP" \
  "$TOP/SPECS/coderic-repos.spec"
rpmbuild -ba \
  --define "_topdir $TOP" \
  "$TOP/SPECS/coderic-logos.spec"
find "$TOP/RPMS" -name '*.rpm' -exec cp -a {} "$OUT/" \;
echo "RPMs en $OUT"
ls -la "$OUT"
