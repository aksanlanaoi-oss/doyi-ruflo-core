# doyi-ruflo-core

Skill orkestrasi multi-agent: Ruflo sebagai buku catatan ledger dan mandor pembagi tugas lokal, koordinator AI sebagai kepala proyek, subagent sebagai pekerja nyata, dan pemilik sebagai bos yang memegang gerbang persetujuan.

Skill ini turunan skill `ruflo` yang dimodifikasi dengan pola skill-creator: struktur, wrapper aman, gerbang persetujuan pemilik, dan aturan kebersihan dikembangkan menjadi lapisan integrasi yang dipakai otomatis untuk tugas besar multi-langkah.

## Isi

- `SKILL.md` — aturan pakai: kapan memakai Ruflo otomatis, kapan tidak, alur kerja, peta routing, gerbang persetujuan, aturan kebersihan daemon/MCP.
- `scripts/` — script orisinal Python (perencana tugas, pemeriksa ledger, laporan ringkas, pemeriksa kebersihan, validator skill), JavaScript Node stdlib (validator rencana, penghitung progres, formatter laporan), dan shell wrapper aman Ruflo. Semua stdlib saja, tanpa API key, telemetri, atau dependensi baru.
- `references/katalog-60-peran.json` — katalog 60 peran siap dipanggil: 8 tipe bawaan Ruflo (coder, tester, reviewer, architect, researcher, optimizer, debugger, documenter) ditambah 52 peran orisinal. 60 adalah katalog peran, bukan 60 subagent berjalan bersamaan; aturan amannya maksimal 3 subagent berat bersamaan, sisanya antre di ledger.
- `references/` — template rencana tugas, contoh ledger generik, tabel lane sumber daya CPU (lokal, Kaggle, InstaBox, ModelScope), dan bukti uji ledger.

## Cara pakai ringkas

1. Install Ruflo lokal (ruvnet/ruflo, MIT) versi terpin, tanpa API key untuk mode pencatatan.
2. Set `RUFLO_BIN` ke biner Ruflo bila tidak ada di PATH.
3. Rencanakan tugas secara kering: `python3 scripts/doyi_ruflo_plan.py --proyek ./ledger/contoh --tugas '[{"peran":"coder","judul":"...","bukti":"..."}]'`
4. Validasi rencana: `node scripts/validasi_rencana.js references/contoh-ledger.json`
5. Catat dan tutup task di Ruflo hanya lewat `scripts/ruflo-aman.sh`, lalu verifikasi tidak ada daemon/MCP tersisa dengan `scripts/cek_kebersihan.py`.

## Batas jujur

Tanpa API key LLM, agent Ruflo hanya mencatat, menugaskan, dan mengarahkan; yang benar-benar bekerja adalah koordinator dan subagent-nya. Spend, API berbayar, publikasi, hapus file, perubahan akun, federation, dan daemon persisten hanya dengan persetujuan eksplisit pemilik. Kredensial tidak pernah diberikan ke agent dan tidak pernah lewat chat.

Skill ini lolos validasi resmi Anthropic skill-creator (`Skill is valid!`) pada 26 Desember 2026. Validator Anthropic (Apache-2.0) tidak ikut didistribusikan di repo ini. Ruflo sendiri adalah proyek ruvnet berlisensi MIT dan tidak ikut didistribusikan di repo ini; repo ini hanya berisi skill dan script orisinalnya.

## English summary

doyi-ruflo-core is an agent-orchestration skill that turns Ruflo into a local task ledger and dispatcher: the coordinator plans and verifies, subagents do the real work, and the owner keeps approval gates for spending, publishing, credentials, and persistent daemons. It ships original Python/JavaScript/shell scripts, a 60-role catalog (8 built-in Ruflo types plus 52 original roles; at most 3 heavy subagents run at once), CPU-lane resource planning, and a generic example ledger. Without an LLM API key, Ruflo only records and routes; it does not execute work. The skill passed Anthropic's official skill-creator validation. Ruflo (ruvnet, MIT) and the Anthropic validator (Apache-2.0) are not redistributed here.

## Lisensi

MIT, lihat `LICENSE`. Kode orisinal skill ini boleh dipakai, diubah, dan didistribusikan dengan menyertakan pemberitahuan lisensi.
