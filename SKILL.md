---
name: ruflo-agent-core
description: "Orkestrasi agent umum berbasis Ruflo untuk agent AI mana pun: Ruflo menjadi buku catatan ledger dan mandor pembagi tugas lokal untuk pekerjaan besar multi-langkah, koordinator agent merencanakan dan memverifikasi, agent/subagent pengguna mengerjakan, pemilik memegang gerbang persetujuan. Gunakan untuk proyek coding, riset, produksi media, atau pekerjaan lain yang punya antrean sub-tugas sejajar; jangan gunakan untuk tugas kecil satu langkah, chat biasa, keputusan pribadi pemilik, atau apa pun yang butuh kredensial, spend, dan publikasi tanpa persetujuan pemilik. Tanpa API berbayar, daemon persisten, federation, atau publikasi tanpa persetujuan eksplisit."
---

# Ruflo Agent Core — orkestrasi agent umum berbasis Ruflo

Skill umum untuk agent AI mana pun. Ruflo adalah **buku kerja dan
mandor pembagi tugas lokal**: koordinator agent menerima tujuan dari
pemilik, memecahnya menjadi sub-tugas, mencatat agent, routing, dan
statusnya di ledger Ruflo, mengerjakan lewat agent/subagent yang
tersedia di runtime pengguna, memverifikasi hasil sendiri, menutup
task dengan bukti, lalu melapor ke pemilik.

Skill ini berasal dari repo `doyi-ruflo-core` yang digeneralisasi
agar siapa saja bisa menginstall dan memakainya, bukan hanya satu
agent atau satu pemilik.

## Batas jujur

Tanpa API key LLM, agent Ruflo hanya mencatat, menugaskan, dan
mengarahkan; yang benar-benar bekerja adalah koordinator dan
agent/subagent pengguna. Jangan pernah mengklaim agent Ruflo
mengeksekusi pekerjaan LLM sendiri bila provider belum dikonfigurasi
pemilik.

## Kapan memakai

- Tugas besar multi-langkah dengan beberapa sub-tugas sejajar.
- Proyek coding, riset, produksi media, analisis, atau install
  banyak komponen yang perlu antrean dan status.
- Pekerjaan yang hasilnya harus diverifikasi per sub-tugas sebelum
  dilaporkan selesai.

## Kapan tidak memakai

- Tugas kecil satu langkah atau chat biasa.
- Keputusan pribadi pemilik.
- Apa pun yang butuh kredensial, spend, publikasi, perubahan akun,
  atau daemon persisten tanpa persetujuan eksplisit pemilik.

## Alur kerja

1. **Terima tujuan** dari pemilik. Bila ambigu, rapikan dengan
   anatomi Role, Task, Context, Reasoning, Stop conditions, Output;
   judul, batasan, dan bukti selesai tidak ditebak.
2. **Pecah tugas** menjadi sub-tugas yang masing-masing punya peran,
   judul hasil akhir, bukti selesai, lane eksekusi, dan kelas sumber
   daya. Gunakan `scripts/ruflo_plan.py` mode kering dulu.
3. **Catat di Ruflo** lewat `scripts/ruflo-aman.sh` saja: init
   proyek ledger terisolasi, spawn agent per peran, buat task,
   assign ke agent yang sesuai.
4. **Kerjakan** dengan agent/subagent runtime pengguna, sejajar bila
   tidak saling bergantung. Bawaan aman: maksimal **3 agent berat
   berjalan bersamaan**, sisanya antre di ledger dan dipanggil
   bergiliran. Sesuaikan dengan RAM, CPU, dan kuota pengguna.
5. **Verifikasi sendiri** tiap hasil terhadap bukti selesainya:
   file ada, tes lolos, angka terukur, tautan terbaca. Hasil agent
   dan catatan Ruflo adalah draf internal sampai terverifikasi.
6. **Tutup task** di Ruflo dengan bukti, baca kembali status ledger,
   pastikan tidak ada daemon/MCP tersisa, lalu lapor ke pemilik
   dengan `scripts/laporan_pemilik.py` atau format setara.

## Katalog 60 peran

`references/katalog-60-peran.json` berisi 60 peran siap dipanggil:
8 tipe bawaan Ruflo (coder, tester, reviewer, architect, researcher,
optimizer, debugger, documenter) ditambah 52 peran orisinal generik
untuk pekerjaan umum. Tiap peran ada tugas, tipe Ruflo, kapan
dipanggil, dan pekerja nyatanya agent/subagent pengguna.

60 adalah katalog peran, **bukan 60 agent berjalan bersamaan**.
Runtime, RAM, dan kuota pengguna membatasi paralel nyata.

## Lane dan sumber daya

Tiap sub-tugas ditandai lane-nya: `lokal`, `cpu cloud`,
`cpu cloud besar`, atau `gpu`. Script perencana mengestimasi RAM/CPU
per kelas tugas dan menghitung pekerja bersamaan yang aman pada
batas 70% RAM lane. Angka kapasitas di
`references/tabel-lane-sumber-daya.md` adalah contoh generik;
sesuaikan dengan mesin pengguna dan cek ulang saat lane dipakai.
Tugas super berat dipecah chunk dengan checkpoint, hasil per chunk
diverifikasi sebelum digabung, karena sesi cloud tidak persisten.

## Gerbang persetujuan pemilik

1. Pemilik memegang keputusan. Spend, API berbayar, publikasi,
   hapus file, perubahan akun, federation, phone pairing, install
   plugin, dan daemon persisten hanya dengan persetujuan eksplisit
   atas tindakan dan nominalnya. Diam bukan persetujuan.
2. Kredensial tidak pernah diberikan ke agent Ruflo dan tidak
   pernah lewat chat; gunakan jalur rahasia resmi runtime pengguna.
3. Wrapper `scripts/ruflo-aman.sh` menolak perintah berbahaya,
   mematikan telemetri, dan mematikan daemon/MCP sesudah perintah.
   Jangan melewati wrapper untuk perintah Ruflo dalam skill ini.

## Install Ruflo

Ruflo adalah proyek ruvnet berlisensi MIT, tidak ikut
didistribusikan di repo ini. Install dari repo resminya
https://github.com/ruvnet/ruflo, misalnya `npm install -g ruflo`,
lalu pastikan perintah `ruflo` ada di PATH atau set
`RUFLO_BIN=/path/ke/ruflo`. Wrapper berhenti dengan pesan jelas bila
Ruflo belum ditemukan. Mode pencatatan tidak butuh API key.

## Scripts

- `scripts/ruflo_plan.py` — perencana ledger dan routing peran,
  mode kering default, eksekusi hanya dengan flag eksplisit.
- `scripts/periksa_ledger.py` — pemeriksa struktur dan status ledger.
- `scripts/laporan_pemilik.py` — laporan ringkas untuk pemilik.
- `scripts/cek_kebersihan.py` — pastikan daemon/MCP tidak tersisa.
- `scripts/validasi_skill.py` — validator struktur skill sederhana.
- `scripts/validasi_rencana.js` — validator rencana dan katalog peran.
- `scripts/progres_ledger.js` — penghitung progres ledger.
- `scripts/format_laporan.js` — formatter laporan markdown.
- `scripts/ruflo-aman.sh` — wrapper aman Ruflo.

Semua script Python dan JavaScript stdlib saja, tanpa API key,
telemetri, atau dependensi baru. Python 3.11+ dan Node.js 20+
disarankan.

## Contoh generik

Tujuan pemilik: "Buat fitur ekspor laporan dan buktikan aman dirilis."
Sub-tugasnya: coder membuat ekspor CSV dengan bukti tes lolos,
researcher membandingkan pustaka grafik, tester menjalankan tes
regresi, reviewer meninjau klaim sebelum rilis. Koordinator mencatat
keempatnya di ledger, mengerjakan maksimal 3 bersamaan, memverifikasi
bukti tiap task, menutupnya, lalu melapor. Contoh ledger ada di
`references/contoh-ledger.json` dan template di
`references/template-rencana-tugas.json`.
