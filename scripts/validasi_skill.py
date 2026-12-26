#!/usr/bin/env python3
"""Validator skill orisinal koordinator (stdlib saja).

Memeriksa frontmatter SKILL.md (name, description), nama folder cocok,
deskripsi cukup jelas, dan file scripts/references yang disebut ada.
Bukan pengganti quick_validate resmi Anthropic; dipakai bila validator
resmi tidak bisa dijalankan, dan hasilnya dilaporkan apa adanya.
"""

import re
import sys
from pathlib import Path


def main() -> int:
    folder = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.cwd()
    skill = folder / "SKILL.md"
    masalah = []
    if not skill.exists():
        print(f"TIDAK VALID: {skill} tidak ada")
        return 1
    teks = skill.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", teks, re.S)
    if not m:
        masalah.append("frontmatter YAML tidak ditemukan")
        depan = ""
    else:
        depan = m.group(1)
    nama = re.search(r"^name:\s*(\S+)\s*$", depan, re.M)
    if not nama:
        masalah.append("name tidak ada di frontmatter")
    elif nama.group(1) != folder.name:
        masalah.append(f"name '{nama.group(1)}' tidak cocok folder '{folder.name}'")
    desk = re.search(r'^description:\s*"?(.+?)"?\s*$', depan, re.M)
    if not desk or len(desk.group(1)) < 80:
        masalah.append("description terlalu pendek atau tidak ada")
    for rujukan in sorted(set(re.findall(r"`((?:scripts|references)/[^`]+)`", teks))):
        if not (folder / rujukan).exists():
            masalah.append(f"rujukan hilang: {rujukan}")
    if masalah:
        print("TIDAK VALID:")
        for x in masalah:
            print(" -", x)
        return 1
    print(f"Skill valid menurut validator orisinal: {folder.name} "
          f"(frontmatter, nama folder, deskripsi, rujukan file lolos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
