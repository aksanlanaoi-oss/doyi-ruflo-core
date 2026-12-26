#!/usr/bin/env python3
"""Pembuat laporan ringkas untuk Bos (pemilik) (orisinal, stdlib saja).

Mengubah ledger JSON menjadi laporan Bahasa Indonesia sederhana:
yang selesai dengan buktinya, yang masih jalan, yang menunggu keputusan.
Tidak mengarang status; hanya membaca file ledger yang diberikan.
"""

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ledger", required=True, help="file JSON ledger")
    ap.add_argument("--judul", default="Laporan kerja", help="judul laporan")
    args = ap.parse_args()

    data = json.loads(Path(args.ledger).expanduser().read_text())
    tugas = data["tugas"] if isinstance(data, dict) else data
    selesai = [t for t in tugas if t.get("status") == "completed"]
    jalan = [t for t in tugas if t.get("status") in ("in_progress", "pending")]
    gagal = [t for t in tugas if t.get("status") in ("failed", "cancelled")]

    print(f"**{args.judul}**")
    print(f"Selesai {len(selesai)} dari {len(tugas)} tugas.")
    for t in selesai:
        bukti = t.get("bukti", "bukti belum dicatat")
        print(f"- Selesai: {t['judul']} ({t.get('peran', '-')}). Bukti: {bukti}")
    for t in jalan:
        print(f"- Masih jalan: {t['judul']} ({t.get('peran', '-')}), status {t['status']}.")
    for t in gagal:
        print(f"- Gagal/batal: {t['judul']}. Sebab: {t.get('bukti', 'belum dicatat')}")
    if not jalan and not gagal:
        print("Tidak ada yang menggantung. Keputusan berikutnya milik Bos (pemilik).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
