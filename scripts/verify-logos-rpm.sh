#!/usr/bin/env bash
# Comprueba que el RPM coderic-logos provee system-logos y lleva rutas GDM/Plymouth.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
COMPOSE_DIR="${COMPOSE_DIR:-/var/tmp/coderic-packages-compose}"
RPM="$(ls "$COMPOSE_DIR"/rpms/coderic-logos-*.rpm 2>/dev/null | head -1 || true)"
if [[ -z "$RPM" ]]; then
  echo "No hay coderic-logos en $COMPOSE_DIR/rpms. Ejecute build-rpms.sh." >&2
  exit 1
fi
echo "Verificando $RPM"
rpm -qp --provides "$RPM" | grep -q '^system-logos '
rpm -qp --provides "$RPM" | grep -q '^fedora-logos '
rpm -qp --conflicts "$RPM" | grep -q 'fedora-logos'
rpm -qlp "$RPM" | grep -q '/usr/share/coderic/pixmaps/logo-gdm.svg'
rpm -qlp "$RPM" | grep -q '/usr/share/plymouth/themes/spinner/watermark.png'
rpm -qlp "$RPM" | grep -q 'zz60-coderic-background.gschema.override'
rpm -qlp "$RPM" | grep -q '/usr/share/pixmaps/fedora-gdm-logo.png'
rpm -qlp "$RPM" | grep -q '/usr/share/gnome-background-properties/coderic.xml'
echo "coderic-logos branding OK"
