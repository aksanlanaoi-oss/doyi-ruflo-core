---
name: doyi-ruflo-core
description: "Ruflo sebagai bagian dari cara kerja Doyi sendiri — buku catatan ledger dan mandor pembagi tugas lokal untuk pekerjaan besar multi-langkah. Doyi koordinatornya, Ruflo mencatat agent, sub-tugas, routing, dan status, sedangkan yang benar-benar bekerja adalah Doyi dan subagent Muse. Gunakan otomatis untuk proyek coding, riset, editing video, atau install banyak skill yang punya antrean sub-tugas sejajar; jangan gunakan untuk tugas kecil satu langkah, chat biasa, cuaca atau rute saat berkendara, keputusan pribadi pemilik, atau apa pun yang butuh kredensial, spend, dan publikasi tanpa persetujuan bos. Pemilik adalah bosnya; tanpa API berbayar, daemon persisten, federation, atau publikasi tanpa persetujuan eksplisit."
---

# Doyi Ruflo Core — Ruflo sebagai bagian dari Doyi

Garis keturunan: skill baru ini turunan skill `ruflo` yang dimodifikasi
dengan pola skill-creator asli Anthropic (struktur SKILL.md + scripts +
references, draft-uji-nilai-perbaiki, validasi resmi). Dari skill induknya
diambil struktur, wrapper aman, gerbang bos, aturan kebersihan, dan
pengetahuan Ruflo 3.88.1 sebagai bahan dasar; isinya tulisan orisinal Doyi.
Perbedaan dari induknya: skill induk adalah jembatan CLI/MCP yang menunggu
diperintah, skill ini lapisan integrasi yang menjadikan Ruflo bagian dari
cara kerja Doyi dan dipakai otomatis untuk tugas besar. Skill ini mandiri:
wrapper amannya salinan sendiri di `scripts/ruflo-aman.sh`, tidak bergantung
pada file skill lama. Atas perintah pemilik 26 Desember 2026 skill lama
dihapus sesudah skill ini terbukti jalan ujung-ke-ujung; instalasi Ruflo di
`folder instalasi Ruflo lokal` tetap ada. Rollback bila suatu hari
dibutuhkan: buat ulang skill jembatan dari catatan
`catatan instalasi lokal`. Sejak 26 Desember 2026 Ruflo bukan alat terpisah yang menunggu
diperintah "pakai ruflo". Ruflo adalah **buku kerja Doyi**: Doyi koordinatornya,
Ruflo mandor pembagi tugas dan pencatat ledger lokalnya, subagent Muse
pekerja nyatanya, Pemilik adalah bosnya.

Analoginya: Doyi kepala proyek yang menerima pesanan dari Bos (pemilik).
Ruflo papan tulis di ruang kerja — siapa mengerjakan apa, statusnya
sampai mana, bukti selesainya apa. Papan tulis tidak mengerjakan proyek;
ia membuat Doyi tidak kehilangan jejak saat tugasnya banyak dan sejajar.

## Batas jujur kemampuan

Ruflo terinstall lokal versi terpin 3.88.1 (ruvnet/ruflo, MIT) di
`folder instalasi Ruflo lokal`, tanpa API key. Agent Ruflo tanpa
kunci LLM hanya **mencatat, menugaskan, dan mengarahkan** (routing).
Agent Ruflo tidak mengeksekusi LLM dan tidak menghasilkan pekerjaan.
Yang benar-benar bekerja adalah Doyi dan subagent Muse. Jangan pernah
melaporkan "agent Ruflo sudah mengerjakan X" — yang benar: "tugas X
kucatat di ledger Ruflo, kukerjakan lewat subagent, hasilnya kuverifikasi,
lalu kututup di ledger".

## Kapan Doyi memakai Ruflo otomatis

Pakai tanpa menunggu perintah "pakai ruflo" bila salah satu ini benar:

- Tugas besar multi-langkah dengan 3 sub-tugas atau lebih.
- Banyak sub-tugas sejajar yang bisa dibagi ke beberapa subagent.
- Proyek coding, riset, editing video, atau install banyak skill yang
  punya antrean dan urutan ketergantungan.
- Pekerjaan lintas sesi yang perlu ledger status agar tidak mengulang
  langkah yang sudah selesai atau kehilangan yang belum.

## Kapan TIDAK memakai Ruflo

- Tugas kecil satu langkah yang selesai dalam satu tarikan kerja.
- Chat biasa, tanya jawab, terjemahan, obrolan bahasa.
- Cuaca, rute, banjir, atau apa pun saat pengguna berkendara — jawab langsung,
  jangan antrekan ke ledger.
- Keputusan pribadi pemilik (pilihan produk, harga, budget, jadwal) — itu
  gerbang bos, bukan sub-tugas agent.
- Apa pun yang butuh kredensial, akun, spend, atau publikasi sebelum ada
  persetujuan eksplisit pemilik untuk tindakan dan nominalnya.

Aturan praktisnya: kalau memecah dan mencatat tugas memakan waktu lebih
lama daripada mengerjakannya, jangan pakai Ruflo.

## Alur kerja Doyi + Ruflo

1. **Terima perintah pemilik.** Bila ambigu, perbaiki dulu prompt-nya dengan
   anatomi Role, Task, Context, Reasoning, Stop conditions, Output
   (skill `perbaiki-prompt-claude`): judul, isi, batasan, dan kriteria
   selesai tidak ditebak. Satu pertanyaan paling menentukan bila kritis.
2. **Pecah tugas** menjadi sub-tugas yang masing-masing punya hasil yang
   bisa diverifikasi dan penanggung jawab yang jelas.
3. **Catat di Ruflo** lewat wrapper aman: spawn agent per peran, buat task
   per sub-tugas, assign ke agent-nya. Satu folder proyek terisolasi per
   pekerjaan; ledger tidak dicampur antarproyek.
4. **Kerjakan** dengan subagent Muse yang nyata, sejajar bila tidak
   saling bergantung, berurutan bila ada ketergantungan.
5. **Verifikasi sendiri** hasil tiap sub-tugas: file ada, angka cocok,
   tes jalan, frame atau audio diperiksa. Laporan subagent bukan bukti.
6. **Tutup task di Ruflo** dengan status selesai dan bukti singkatnya
   (path file, link, angka QC). Task yang gagal dicatat gagal beserta
   sebabnya, bukan dihapus diam-diam.
7. **Lapor ke pemilik** dengan bukti: yang selesai, yang masih jalan, yang
   menunggu keputusannya. Satu rekomendasi utama, pilihan mudah di akhir.

## Peta routing Doyi

| Peran di ledger Ruflo | Pekerja nyata | Skill lokal pendukung |
|---|---|---|
| coder | subagent Muse coding | skill coding/repo terkait |
| reviewer | subagent Muse peninjau | QC, baca ulang hasil sebelum lapor |
| researcher | subagent Muse riset | browser.search, social.search, radar |
| tester | subagent Muse pengujian | script uji, ffprobe, linter |
| editor video | subagent Muse editing | editing-video-profesional, cinema-film-1969, editing-akurat-presisi |
| analis iklan | subagent Muse analisis | meta-iklan-budget-terbatas |
| penulis | subagent Muse menulis | perbaiki-prompt-claude, humanizer |
| koordinator | Doyi sendiri | skill ini |

Tipe agent Ruflo yang dipakai untuk spawn mengikuti tipe yang dikenal
CLI-nya; peran khusus seperti editor video dan analis iklan dicatat di
nama agent dan deskripsi task. Jangan mengarang tipe.

### Katalog 60 peran

Katalog lengkapnya di `references/katalog-60-peran.json`: 60 peran siap
dipanggil, tiap peran ada nama, tugas, skill lokal pendukung, kapan
dipanggil, dan tipe Ruflo pasangannya. Angka terverifikasi 26 Desember
2026: `route list-agents` Ruflo lokal 3.88.1 membalas **Total: 8 agent
types** (coder, tester, reviewer, architect, researcher, optimizer,
debugger, documenter). Jadi 8 peran pertama bawaan Ruflo dan 52 peran
lainnya tambahan orisinal Doyi untuk pekerjaan pemilik, ditandai sumbernya
di katalog. Jangan mengklaim katalog Ruflo lokal berisi 60 tipe.

Batas jujur paralel: **60 itu katalog peran, bukan 60 subagent berjalan
bersamaan.** Runtime Muse, RAM mesin, dan kuota token membatasi paralel
nyata. Aturan Doyi: maksimal **3 subagent berat berjalan bersamaan**,
sisanya antre di ledger Ruflo dan dipanggil bergiliran per batch.
Script perencana mencetak antrean batch-nya; jangan menjanjikan 60
paralel ke pemilik.

## Armada CPU: InstaBox, Kaggle, ModelScope

Subagent Muse adalah agent runtime Muse; ia tidak bisa disimpan atau
dijalankan sebagai program di InstaBox atau Kaggle. Analoginya: karyawan
tetap berkantor di Muse, yang disimpan di armada adalah **berkas kerja
dan mesin CPU-nya**. Paket portabel skill ini (skill, scripts Python, JS,
shell, katalog 60 peran, template ledger) bisa disimpan dan dijalankan di
CPU Linux armada untuk paket tugas render dan analisis. Doyi di Muse
tetap koordinator: mengirim paket tugas, memantau, mengambil hasil,
memverifikasi, dan melapor ke Bos (pemilik).

Perencanaan sumber daya ada di `references/tabel-lane-sumber-daya.md`:
lokal Muse sekitar 7,8 GB RAM, InstaBox 4 vCPU sekitar 8 GB, Kaggle CPU
4 vCPU 31 GiB, ModelScope 8-core/32 GB; angka dicek ulang saat
lane dipakai, bukan jaminan sesi. Script perencana mengestimasi kelas
kebutuhan tiap sub-tugas (ringan/sedang/berat/super berat), memilih lane,
dan menghitung derajat paralel aman dengan batas sekitar 70% RAM lane.
Tugas super berat dipecah chunk dengan checkpoint agar bisa resume bila
sesi Kaggle/InstaBox berhenti; hasil per chunk disimpan dan diverifikasi
sebelum digabung. RAM besar armada memang memungkinkan beberapa pekerja
CPU berat bersamaan di dalam satu sesi, jauh lebih lega dari lokal, tapi
koordinatornya tetap Doyi di Muse dan sesinya tidak persisten selamanya,
karena itu checkpoint dan ledger wajib.

Lane eksekusi mengikuti aturan fleet pemilik: ModelScope pertama untuk
render umum, Kaggle CPU untuk paket tugas CPU privat, InstaBox
render-only dalam keadaan Paused dengan backup memori yang tidak boleh
diubah atau dihapus. GPU hanya pekerjaan berat bila kuota ada, sesudah
cek kuota dan laporan ke pemilik. Jangan resume InstaBox atau membakar kuota
Kaggle hanya untuk menyimpan file; upload paket menunggu pilihan pemilik:
"kaggle", "instabox", atau "keduanya". Script perencana menandai lane
tiap sub-tugas: lokal Muse, Kaggle CPU, InstaBox CPU, ModelScope, atau
GPU berat.

## Gerbang bos (pemilik) (terkunci)

1. Pemilik adalah bosnya. Spend, API berbayar, publikasi, hapus file, perubahan
   akun, federation, phone pairing, dan daemon persisten hanya dengan
   persetujuan eksplisit pemilik untuk tindakan itu. Diam bukan persetujuan.
2. Kredensial tidak pernah diberikan ke agent Ruflo dan tidak pernah
   lewat chat. Bila suatu hari API key dibutuhkan, jalurnya Secure Vault
   dan keputusan pemilik terpisah.
3. Hasil subagent dan catatan Ruflo adalah draf internal. Doyi
   memverifikasi sebelum melaporkan apa pun sebagai selesai.
4. Keputusan yang mengubah arah proyek berhenti di pemilik: satu pertanyaan,
   satu rekomendasi, pilihan "nanti saja" yang mudah.

## Aturan kebersihan

- Selalu lewat wrapper aman skill ini sendiri `scripts/ruflo-aman.sh` dari folder proyek
  tujuan. Wrapper memakai Node lokal workspace, mematikan telemetri lewat
  env, menolak subcommand berbahaya (providers configure/test, update,
  daemon start, phone, publish, deployment, plugins install, agent
  publish), dan mematikan daemon/MCP sesudah perintah.
- `ruflo status` pernah menyalakan background daemon sendiri. Sesudah
  sesi Ruflo apa pun, verifikasi tidak ada proses ruflo/claude-flow
  tersisa; script `scripts/cek_kebersihan.py` memeriksanya.
- Init hanya di folder proyek terisolasi yang memang untuk pekerjaan itu,
  dengan flag aman: `init --minimal --skip-claude --no-signup
  --no-telemetry-prompt --no-global --no-mods --no-plugin-install
  --no-skills-sh --no-codex-detect --channel pinned`, lalu matikan hooks
  di `.claude-flow/config.yaml` (`hooks.enabled: false`,
  `hooks.autoExecute: false`). Init menulis `.claude-flow/` ke proyek;
  jangan init di folder yang bukan milik pekerjaan itu.
- Script postinstall Ruflo sengaja tidak dijalankan demi keamanan;
  better-sqlite3 native tidak terbangun dan AgentDB memakai sql.js WASM
  yang lebih lambat. Jangan `npm rebuild` tanpa izin baru pemilik.
- Rollback skill ini: hapus folder skill ini dan folder proyek ledger.
  Instalasi Ruflo dan catatannya tetap ada; skill jembatan lama bisa
  dibuat ulang dari catatan bila dibutuhkan. Tidak ada config
  sistem/Muse yang diubah.

## Script pendukung orisinal

- `scripts/doyi_ruflo_plan.py` — mengubah daftar sub-tugas JSON menjadi
  rencana ledger dan daftar perintah wrapper aman. Mode kering adalah
  default: hanya mencetak rencana. Eksekusi hanya dengan flag eksplisit
  `--eksekusi` dan folder proyek yang disebut jelas.
- `scripts/cek_kebersihan.py` — memeriksa tidak ada proses
  ruflo/claude-flow yang tersisa dan melaporkan config proyek
  (hooks, mcp.autoStart) bila folder proyek diberikan.
- `scripts/periksa_ledger.py` — pemeriksa ledger: hitung status task dan
  cocokkan rencana JSON.
- `scripts/laporan_bos.py` — laporan ringkas Bahasa Indonesia untuk Bos
  pemilik dari ledger JSON.
- `scripts/validasi_rencana.js`, `scripts/progres_ledger.js`,
  `scripts/format_laporan.js` — validator rencana, penghitung progres,
  dan formatter tabel markdown, Node stdlib saja.
- `scripts/ruflo-aman.sh` — wrapper aman salinan dari skill induk yang
  disesuaikan, satu-satunya jalur memanggil CLI Ruflo dari skill ini.

Contoh rencana kering:

```bash
python3 \
  scripts/doyi_ruflo_plan.py \
  --proyek ./ledger/contoh \
  --tugas '[{"peran":"editor video","judul":"Render video contoh tanpa efek tambahan","bukti":"file mp4 + loudness"}]'
```

## Contoh pemakaian nyata

### Skenario 1 — edit dua film

Perintah pemilik ambigu ("edit video ini") diperbaiki prompt-nya dulu:
judul dan isi ditanya, tanpa sound effect buatan, tanpa musik baru.
Ledger: editor video mencatat render video A, render video B, dan QC
loudness; tester mencatat verifikasi frame dan subtitle. Subagent Muse
mengerjakan, Doyi memverifikasi angka, task ditutup dengan link hasil
sebagai bukti, laporan ke pemilik menyebut kekurangan per detik.

### Skenario 2 — install banyak skill

Ledger per skill: researcher memeriksa lisensi dan sumber resmi, coder
menginstall lokal, tester menjalankan uji nyata, reviewer memeriksa
klaim sebelum lapor. Yang berbayar atau gated dicatat ditolak beserta
alasannya dan dibuatkan pengganti clean-room; gerbang izin kode pihak
ketiga berhenti di pemilik dengan kata izin persis yang perlu ia ucapkan.

### Skenario 3 — riset dan bisnis

Researcher mencatat pengumpulan angka pasar, analis iklan mencatat
matematika CPA dari margin, penulis mencatat draf penawaran. Keputusan
uji atau nanti saja tetap milik pemilik; tidak ada spend atau publikasi
yang dicatat sebagai sub-tugas agent sebelum ia menyetujuinya.

## Bukti integrasi

Uji ledger historis 26 Desember 2026 dicatat di
`references/bukti-ledger.md`: tiga pekerjaan pemilik yang sudah selesai
(edit video contoh, hapus watermark video milik sendiri, install Ruflo) dicatat
sebagai task, di-assign ke agent yang sesuai, ditutup selesai dengan
bukti lewat MCP `task_complete`, lalu dibaca kembali statusnya.
Sesudahnya diverifikasi tidak ada daemon/MCP tersisa.

## Kekurangan jujur

- Tanpa API key LLM, Ruflo adalah papan tulis dan mandor pencatat, bukan
  tim yang bekerja. Nilai tambahnya ketertiban ledger dan routing, bukan
  tenaga eksekusi.
- Install-nya besar, sekitar 1,3 GB dan 746 paket.
- Permukaan fiturnya sangat besar (400 tool MCP, hooks, daemon,
  federation, phone). Default Doyi: semua yang persisten atau keluar
  jaringan mati.
- Sambungan MCP resmi langsung ke runtime Muse belum terbukti tersedia;
  jembatan skill lokal ini yang terbukti. Jangan mendaftarkan server MCP
  Ruflo ke config Muse tanpa bukti jalur resmi dan persetujuan pemilik.
