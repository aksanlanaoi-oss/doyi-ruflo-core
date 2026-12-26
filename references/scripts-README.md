# Scripts doyi-ruflo-core

Semua script orisinal tulisan Doyi, stdlib saja, tanpa API key, tanpa
telemetri, tanpa dependensi baru. Python memakai
`python3` (python3 sistem VM ini
stdlib-nya tidak lengkap). JavaScript memakai Node lokal workspace
`node`.

| Script | Bahasa | Gunanya | Contoh |
|---|---|---|---|
| `ruflo-aman.sh` | shell | Wrapper aman salinan dari skill induk ruflo, disesuaikan: telemetri mati lewat env, tolak perintah berbahaya, matikan daemon/MCP sesudah perintah | `scripts/ruflo-aman.sh --version` |
| `doyi_ruflo_plan.py` | Python | Perencana ledger: sub-tugas JSON menjadi rencana perintah wrapper, mode kering default, eksekusi hanya dengan `--eksekusi` | lihat SKILL.md |
| `periksa_ledger.py` | Python | Pemeriksa ledger: hitung status task di proyek dan cocokkan rencana JSON | `--proyek <folder> --rencana references/contoh-ledger.json` |
| `laporan_bos.py` | Python | Laporan ringkas Bahasa Indonesia untuk Bos (pemilik) dari ledger JSON | `--ledger references/contoh-ledger.json` |
| `cek_kebersihan.py` | Python | Pastikan tidak ada proses ruflo/claude-flow tersisa dan config proyek tidak persisten | `--proyek <folder>` |
| `validasi_rencana.js` | JavaScript | Validator rencana tugas JSON: peran sah, judul jelas, bukti selesai wajib | `node scripts/validasi_rencana.js references/contoh-ledger.json` |
| `progres_ledger.js` | JavaScript | Penghitung progres selesai per peran dan total | `node scripts/progres_ledger.js references/contoh-ledger.json` |
| `format_laporan.js` | JavaScript | Formatter ledger JSON menjadi tabel markdown | `node scripts/format_laporan.js references/contoh-ledger.json` |

Template rencana ada di `template-rencana-tugas.json`. Contoh ledger
nyata tiga pekerjaan pemilik ada di `contoh-ledger.json`. Bukti uji
integrasi ada di `bukti-ledger.md`.
