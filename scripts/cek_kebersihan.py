#!/usr/bin/env python3
"""Pemeriksa kebersihan sesudah sesi Ruflo (orisinal, stdlib saja).

Memastikan tidak ada proses ruflo/claude-flow yang tersisa jalan, dan
bila folder proyek diberikan, melaporkan setelan hooks dan mcp.autoStart
dari .claude-flow/config.yaml proyek itu. Keluar dengan kode 1 bila ada
proses tersisa atau setelan persisten yang menyala.
"""

import argparse
import subprocess
import sys
from pathlib import Path


def proses_tersisa() -> list[str]:
    hasil = subprocess.run(["ps", "-eo", "pid,args"], capture_output=True,
                           text=True, timeout=30)
    sisa = []
    for baris in hasil.stdout.splitlines()[1:]:
        rendah = baris.lower()
        if "cek_kebersihan" in rendah or "ps -eo" in rendah:
            continue
        if "ruflo" in rendah or "claude-flow" in rendah:
            sisa.append(baris.strip())
    return sisa


def baca_config(proyek: Path) -> list[str]:
    config = proyek / ".claude-flow" / "config.yaml"
    if not config.exists():
        return [f"config tidak ditemukan: {config}"]
    temuan = []
    for baris in config.read_text(errors="replace").splitlines():
        s = baris.strip()
        if s.startswith(("enabled:", "autoExecute:", "autoStart:")):
            temuan.append(s)
    return temuan or ["tidak ada baris hooks/autoStart terbaca di config"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--proyek", help="folder proyek ledger (opsional)")
    args = ap.parse_args()

    masalah = False
    sisa = proses_tersisa()
    if sisa:
        masalah = True
        print("PROSES RUFLO TERSISA:")
        for baris in sisa:
            print(" ", baris)
    else:
        print("Proses ruflo/claude-flow tersisa: tidak ada. Bersih.")

    if args.proyek:
        proyek = Path(args.proyek).expanduser()
        print(f"Config proyek {proyek}:")
        for baris in baca_config(proyek):
            print(" ", baris)
            if baris.endswith(": true"):
                masalah = True
                print("   ^ PERINGATAN: setelan persisten menyala")

    return 1 if masalah else 0


if __name__ == "__main__":
    raise SystemExit(main())
