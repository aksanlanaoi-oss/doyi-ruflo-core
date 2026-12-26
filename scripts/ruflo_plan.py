#!/usr/bin/env python3
"""Perencana ledger Ruflo Agent Core (orisinal, stdlib saja).

Mengubah daftar sub-tugas JSON menjadi rencana ledger dan daftar perintah
wrapper aman Ruflo. Mode kering adalah default: hanya mencetak rencana,
tidak menjalankan apa pun. Eksekusi hanya dengan flag --eksekusi dan
folder proyek yang disebut eksplisit.

Format --tugas: JSON list, tiap item objek dengan kunci:
  peran  (wajib) peran di ledger, mis. "editor video"
  judul  (wajib) judul sub-tugas
  bukti  (opsional) bukti selesai yang akan diverifikasi koordinator
  tipe   (opsional) tipe agent Ruflo; ditebak dari peran bila kosong
"""

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path

WRAPPER = Path(__file__).resolve().parent / "ruflo-aman.sh"
KATALOG = Path(__file__).resolve().parent.parent / "references" / "katalog-60-peran.json"
MAKS_BERJALAN = 3  # batas subagent berat bersamaan; sisanya antre di ledger
LANE_SAH = {"lokal", "cpu cloud", "cpu cloud besar", "gpu"}
# Kapasitas contoh; cek mesin pengguna saat lane dipakai.
# Contoh kapasitas; sesuaikan dengan mesin pengguna.
RAM_LANE_GB = {"lokal": 8.0, "cpu cloud": 16.0, "cpu cloud besar": 32.0, "gpu": 16.0}
# Estimasi kebutuhan per kelas: (RAM GB, CPU core)
KELAS = {"ringan": (0.5, 0.5), "sedang": (2.0, 1.0),
         "berat": (6.0, 2.0), "super berat": (12.0, 4.0)}

# Tipe agent Ruflo untuk spawn.
PETA_TIPE = {
    "coder": "coder",
    "programmer": "coder",
    "reviewer": "reviewer",
    "peninjau": "reviewer",
    "researcher": "researcher",
    "riset": "researcher",
    "peneliti": "researcher",
    "tester": "tester",
    "penguji": "tester",
    "editor video": "coder",
    "editor media": "coder",
    "analis iklan": "researcher",
    "penulis": "researcher",
    "koordinator": "reviewer",
}

# Tipe task Ruflo berbeda dari tipe agent; enum CLI task create:
# implementation, bug-fix, refactoring, testing, documentation,
# research, review, optimization, security, custom.
PETA_TIPE_TASK = {
    "coder": "implementation",
    "reviewer": "review",
    "researcher": "research",
    "tester": "testing",
    "editor video": "custom",
    "analis iklan": "research",
    "penulis": "documentation",
    "koordinator": "review",
}

INIT_FLAGS = [
    "init", "--minimal", "--skip-claude", "--no-signup",
    "--no-telemetry-prompt", "--no-global", "--no-mods",
    "--no-plugin-install", "--no-skills-sh", "--no-codex-detect",
    "--channel", "pinned",
]


def nama_agent(peran: str, urut: int) -> str:
    bersih = "".join(c if c.isalnum() else "-" for c in peran.lower())
    bersih = "-".join(filter(None, bersih.split("-")))
    return f"agent-{bersih}-{urut}"


def buat_rencana(proyek: Path, tugas: list[dict]) -> list[list[str]]:
    perintah: list[list[str]] = []
    if not (proyek / ".claude-flow").exists():
        perintah.append(INIT_FLAGS)
    agent_per_peran: dict[str, str] = {}
    for i, item in enumerate(tugas, start=1):
        peran = str(item["peran"]).strip()
        judul = str(item["judul"]).strip()
        bukti = str(item.get("bukti", "")).strip()
        tipe = str(item.get("tipe") or PETA_TIPE.get(peran.lower(), "researcher"))
        if peran not in agent_per_peran:
            nama = nama_agent(peran, len(agent_per_peran) + 1)
            agent_per_peran[peran] = nama
            perintah.append(["agent", "spawn", "-t", tipe, "--name", nama])
        deskripsi = judul if not bukti else f"{judul} | Bukti selesai: {bukti}"
        tipe_task = PETA_TIPE_TASK.get(peran.lower(), "custom")
        perintah.append([
            "task", "create", "-t", tipe_task, "-d", deskripsi,
            "-a", agent_per_peran[peran],
        ])
    perintah.append(["task", "list", "--all"])
    return perintah


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--proyek", required=True, help="folder proyek ledger terisolasi")
    ap.add_argument("--tugas", required=True, help="JSON list sub-tugas")
    ap.add_argument("--eksekusi", action="store_true",
                    help="jalankan perintah lewat wrapper aman (default mode kering)")
    args = ap.parse_args()

    try:
        tugas = json.loads(args.tugas)
    except json.JSONDecodeError as e:
        print(f"JSON --tugas tidak valid: {e}", file=sys.stderr)
        return 2
    if not isinstance(tugas, list) or not tugas:
        print("--tugas harus JSON list tidak kosong", file=sys.stderr)
        return 2
    for item in tugas:
        if isinstance(item, dict) and item.get("lane") and \
                str(item["lane"]).strip().lower() not in LANE_SAH:
            print(f"Lane '{item['lane']}' tidak sah; pilihan: "
                  + ", ".join(sorted(LANE_SAH)), file=sys.stderr)
            return 2
        if not isinstance(item, dict) or not item.get("peran") or not item.get("judul"):
            print("Tiap sub-tugas wajib punya 'peran' dan 'judul'", file=sys.stderr)
            return 2

    katalog = {}
    if KATALOG.exists():
        data = json.loads(KATALOG.read_text())
        katalog = {k["nama"].lower(): k for k in data["peran"]}
    for item in tugas:
        peran = str(item["peran"]).strip()
        if katalog and peran.lower() not in katalog:
            print(f"Peran '{peran}' tidak ada di katalog 60 peran Ruflo Agent Core",
                  file=sys.stderr)
            return 2
        if katalog and not item.get("tipe"):
            item["tipe"] = katalog[peran.lower()]["tipe_ruflo"]

    proyek = Path(args.proyek).expanduser()
    perintah = buat_rencana(proyek, tugas)

    print(f"Proyek ledger : {proyek}")
    print(f"Sub-tugas     : {len(tugas)}")
    print(f"Katalog peran : {len(katalog)} peran siap dipanggil "
          f"(bukan {len(katalog)} berjalan bersamaan)")
    # Estimasi sumber daya dan derajat paralel aman per lane (70% RAM).
    print("Estimasi sumber daya per sub-tugas:")
    per_lane: dict[str, list[float]] = {}
    for t in tugas:
        kelas = str(t.get("kelas", "sedang")).strip().lower()
        ram, cpu = KELAS.get(kelas, KELAS["sedang"])
        lane = str(t.get("lane", "lokal")).strip().lower()
        per_lane.setdefault(lane, []).append(ram)
        chunk = ""
        if kelas == "super berat":
            chunk = " | pecah chunk + checkpoint, verifikasi per chunk"
        print(f"  {t['judul']}: kelas {kelas}, RAM ~{ram} GB, "
              f"CPU ~{cpu} core, lane {lane}{chunk}")
    for lane, daftar in per_lane.items():
        batas = RAM_LANE_GB.get(lane, 8.0) * 0.70
        bersamaan, total = 0, 0.0
        for ram in sorted(daftar):
            if bersamaan < MAKS_BERJALAN and total + ram <= batas:
                bersamaan += 1
                total += ram
        print(f"  Lane {lane}: RAM {RAM_LANE_GB.get(lane, 8.0)} GB, "
              f"batas aman 70% = {batas:.1f} GB, pekerja bersamaan aman "
              f"{bersamaan} dari {len(daftar)} sub-tugas lane ini")
    for awal in range(0, len(tugas), MAKS_BERJALAN):
        batch = tugas[awal:awal + MAKS_BERJALAN]
        nama = ", ".join(
            f"{t['peran']} [{t.get('lane', 'lokal')}]: {t['judul']}"
            for t in batch)
        print(f"  Antrean batch {awal // MAKS_BERJALAN + 1} "
              f"(maks {MAKS_BERJALAN} berjalan): {nama}")
    print(f"Mode          : {'EKSEKUSI' if args.eksekusi else 'KERING (tidak menjalankan apa pun)'}")
    print("Rencana perintah wrapper aman:")
    for cmd in perintah:
        print("  cd", shlex.quote(str(proyek)), "&&",
              shlex.quote(str(WRAPPER)), shlex.join(cmd))

    if not args.eksekusi:
        print("\nMode kering selesai. Tambahkan --eksekusi untuk menjalankan.")
        return 0

    proyek.mkdir(parents=True, exist_ok=True)
    for cmd in perintah:
        print(f"\n$ ruflo-aman.sh {shlex.join(cmd)}")
        hasil = subprocess.run([str(WRAPPER), *cmd], cwd=proyek,
                               capture_output=True, text=True, timeout=320)
        sys.stdout.write(hasil.stdout)
        sys.stderr.write(hasil.stderr)
        if hasil.returncode != 0:
            print(f"Berhenti: perintah gagal dengan kode {hasil.returncode}",
                  file=sys.stderr)
            return hasil.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
