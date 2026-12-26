#!/usr/bin/env bash
# Wrapper aman Ruflo untuk agent AI mana pun.
# - Telemetri/skills.sh dimatikan lewat env. Set RUFLO_BIN bila biner Ruflo tidak ada di PATH.
# - Menolak subcommand yang butuh kredensial, spend, jaringan keluar,
#   atau proses persisten.
# - Mematikan daemon dan MCP sesudah perintah selesai (status Ruflo
#   pernah menyalakan daemon sendiri).
set -u

RUFLO_BIN="${RUFLO_BIN:-ruflo}"
export DO_NOT_TRACK=1
export RUFLO_NO_SKILLS_SH=1
export CI=1
export NO_COLOR=1
export TERM=dumb

if ! command -v "$RUFLO_BIN" >/dev/null 2>&1 && [ ! -x "$RUFLO_BIN" ]; then
  echo "Ruflo belum ditemukan (RUFLO_BIN=$RUFLO_BIN)." >&2
  echo "Install Ruflo dari repo resminya https://github.com/ruvnet/ruflo (mis. npm install -g ruflo), lalu pastikan 'ruflo' ada di PATH atau set RUFLO_BIN=/path/ke/ruflo." >&2
  exit 1
fi

# Blokir perintah berbahaya / butuh persetujuan terpisah pemilik.
case "${1:-}" in
  update|phone|deployment|publish)
    echo "Ditolak wrapper aman: 'ruflo $1' butuh persetujuan eksplisit pemilik." >&2
    exit 2
    ;;
  providers)
    if [ "${2:-}" = "configure" ] || [ "${2:-}" = "test" ]; then
      echo "Ditolak wrapper aman: konfigurasi/tes provider butuh keputusan API key pemilik (jalur Secure Vault, bukan chat)." >&2
      exit 2
    fi
    ;;
  daemon)
    if [ "${2:-}" = "start" ]; then
      echo "Ditolak wrapper aman: daemon persisten tidak diaktifkan tanpa persetujuan pemilik." >&2
      exit 2
    fi
    ;;
  plugins)
    if [ "${2:-}" = "install" ]; then
      echo "Ditolak wrapper aman: install plugin butuh inspeksi dan persetujuan pemilik." >&2
      exit 2
    fi
    ;;
  agent)
    if [ "${2:-}" = "publish" ]; then
      echo "Ditolak wrapper aman: publish agent butuh persetujuan eksplisit pemilik." >&2
      exit 2
    fi
    ;;
esac

cleanup() {
  timeout 30 "$RUFLO_BIN" daemon stop >/dev/null 2>&1 || true
  timeout 30 "$RUFLO_BIN" mcp stop >/dev/null 2>&1 || true
}
trap cleanup EXIT

timeout 300 "$RUFLO_BIN" "$@"
exit $?
