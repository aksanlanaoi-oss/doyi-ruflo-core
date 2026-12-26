#!/usr/bin/env python3
"""Pemeriksa ledger Ruflo koordinator (orisinal, stdlib saja).

Membaca daftar task dari proyek ledger lewat wrapper aman skill ini,
menghitung statusnya, dan memeriksa sub-tugas rencana JSON (bila diberikan)
sudah tercatat. Keluar kode 1 bila ada task gagal atau rencana belum tercatat.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

WRAPPER = Path(__file__).resolve().parent / "ruflo-aman.sh"


def daftar_task(proyek: Path) -> str:
    hasil = subprocess.run([str(WRAPPER), "task", "list", "--all"],
                           cwd=proyek, capture_output=True, text=True, timeout=320)
    if hasil.returncode != 0:
        print(hasil.stdout, hasil.stderr, file=sys.stderr)
        raise SystemExit(f"task list gagal, kode {hasil.returncode}")
    return hasil.stdout


def hitung_status(teks: str) -> dict[str, int]:
    status = {}
    for nama in ("completed", "in_progress", "pending", "failed", "cancelled"):
        status[nama] = len(re.findall(rf"\b{nama}\b", teks))
    return status


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--proyek", required=True, help="folder proyek ledger")
    ap.add_argument("--rencana", help="file JSON rencana sub-tugas (opsional)")
    args = ap.parse_args()

    proyek = Path(args.proyek).expanduser()
    teks = daftar_task(proyek)
    status = hitung_status(teks)
    total = sum(status.values())
    print(f"Proyek ledger : {proyek}")
    print(f"Total task    : {total}")
    for nama, jumlah in status.items():
        print(f"  {nama:<12}: {jumlah}")

    masalah = status["failed"] > 0
    if args.rencana:
        data = json.loads(Path(args.rencana).expanduser().read_text())
        rencana = data["tugas"] if isinstance(data, dict) else data
        for item in rencana:
            judul = item["judul"]
            kata = judul.split("|")[0].strip()[:28]
            tercatat = kata.lower() in teks.lower()
            print(f"  rencana '{judul}': {'tercatat' if tercatat else 'BELUM tercatat'}")
            masalah = masalah or not tercatat
    return 1 if masalah else 0


if __name__ == "__main__":
    raise SystemExit(main())
