# Script Ruflo Agent Core

Semua script orisinal, stdlib saja, tanpa API key dan tanpa telemetri.
Python 3.11+ dan Node.js 20+ disarankan.

| Script | Bahasa | Fungsi | Contoh |
|---|---|---|---|
| `ruflo_plan.py` | Python | rencana ledger, routing peran, estimasi RAM/lane, antrean maks 3; mode kering default | `--proyek ./ledger/contoh --tugas '[...]'` |
| `periksa_ledger.py` | Python | periksa struktur dan status ledger JSON | `--ledger references/contoh-ledger.json` |
| `laporan_pemilik.py` | Python | laporan ringkas untuk pemilik | `--ledger references/contoh-ledger.json` |
| `cek_kebersihan.py` | Python | pastikan tidak ada daemon/MCP Ruflo tersisa | tanpa argumen |
| `validasi_skill.py` | Python | validator struktur skill sederhana | folder skill |
| `validasi_rencana.js` | JavaScript | validator rencana tugas dan katalog 60 peran | `references/contoh-ledger.json` |
| `progres_ledger.js` | JavaScript | hitung progres ledger | `references/contoh-ledger.json` |
| `format_laporan.js` | JavaScript | formatter laporan markdown | `references/contoh-ledger.json` |
| `ruflo-aman.sh` | Shell | wrapper Ruflo: telemetri mati, tolak perintah berbahaya, matikan daemon/MCP sesudah perintah | `scripts/ruflo-aman.sh --version` |

Wrapper mencari `ruflo` di PATH atau variabel `RUFLO_BIN`. Bila Ruflo
belum terinstall, wrapper berhenti dengan pesan cara install, bukan
gagal diam-diam.
