# ruflo-agent-core

Skill orkestrasi agent umum berbasis [Ruflo](https://github.com/ruvnet/ruflo):
Ruflo menjadi buku catatan ledger dan mandor pembagi tugas lokal,
koordinator agent merencanakan dan memverifikasi, agent/subagent
pengguna mengerjakan, dan pemilik memegang gerbang persetujuan untuk
spend, publikasi, kredensial, dan daemon persisten.

Repo ini adalah generalisasi dari repo asal `doyi-ruflo-core` agar
siapa saja bisa menginstall dan memakainya dengan agent AI mana pun,
bukan hanya satu agent atau satu pemilik.

## Isi

- `SKILL.md` — aturan pakai: kapan memakai Ruflo, alur kerja,
  katalog peran, lane sumber daya, gerbang persetujuan, kebersihan
  daemon/MCP.
- `scripts/` — script orisinal Python (perencana tugas, pemeriksa
  ledger, laporan pemilik, pemeriksa kebersihan, validator skill),
  JavaScript Node stdlib (validator rencana, penghitung progres,
  formatter laporan), dan shell wrapper aman Ruflo. Stdlib saja,
  tanpa API key, telemetri, atau dependensi baru.
- `references/katalog-60-peran.json` — 60 peran siap dipanggil:
  8 tipe bawaan Ruflo ditambah 52 peran orisinal generik. Bukan 60
  agent berjalan bersamaan; bawaan aman maksimal 3 agent berat
  bersamaan, sisanya antre di ledger.
- `references/` — template rencana tugas, contoh ledger generik,
  tabel lane sumber daya contoh, dan panduan script.

## Cara install

1. Clone repo ini:

   ```sh
   git clone https://github.com/aksanlanaoi-oss/doyi-ruflo-core.git ruflo-agent-core
   ```

2. Salin foldernya ke direktori skills agent kamu, misalnya:

   ```sh
   cp -r ruflo-agent-core ~/.agent/skills/ruflo-agent-core
   ```

   Sesuaikan tujuan dengan runtime agent yang kamu pakai. Nama
   skill di `SKILL.md` adalah `ruflo-agent-core`.

3. Install Ruflo dari repo resminya (ruvnet/ruflo, MIT), misalnya:

   ```sh
   npm install -g ruflo
   ruflo --version
   ```

   Mode pencatatan tidak butuh API key. Bila biner Ruflo tidak ada
   di PATH, set `RUFLO_BIN=/path/ke/ruflo`. Wrapper berhenti dengan
   pesan jelas bila Ruflo belum ditemukan.

4. Uji contoh generik ujung-ke-ujung (mode kering, tidak
   menjalankan apa pun):

   ```sh
   cd ruflo-agent-core
   python3 scripts/ruflo_plan.py --proyek ./ledger/contoh \
     --tugas '[{"peran":"coder","judul":"Buat fitur ekspor CSV","bukti":"tes ekspor lolos"},{"peran":"reviewer","judul":"Tinjau hasil sebelum rilis","bukti":"daftar temuan"}]'
   node scripts/validasi_rencana.js references/contoh-ledger.json
   node scripts/progres_ledger.js references/contoh-ledger.json
   python3 scripts/laporan_pemilik.py --ledger references/contoh-ledger.json
   ```

   Python 3.11+ dan Node.js 20+ disarankan. Untuk mencatat sungguhan
   ke Ruflo, tambahkan `--eksekusi` pada perencana; semua perintah
   Ruflo berjalan lewat `scripts/ruflo-aman.sh`.

## Batas jujur

Tanpa API key LLM, agent Ruflo hanya mencatat, menugaskan, dan
mengarahkan; yang benar-benar bekerja adalah koordinator dan
agent/subagent pengguna. Spend, API berbayar, publikasi, hapus file,
perubahan akun, federation, dan daemon persisten hanya dengan
persetujuan eksplisit pemilik. Kredensial tidak pernah diberikan ke
agent dan tidak pernah lewat chat.

Ruflo sendiri adalah proyek ruvnet berlisensi MIT dan tidak ikut
didistribusikan di repo ini; repo ini hanya berisi skill dan script
orisinalnya.

## English summary

ruflo-agent-core is a general agent-orchestration skill for any AI
agent runtime. Ruflo acts as a local task ledger and dispatcher: the
coordinator plans and verifies, the user's agents/subagents do the
real work, and the owner keeps approval gates for spending,
publishing, credentials, and persistent daemons. It ships original
Python/JavaScript/shell scripts (stdlib only), a generic 60-role
catalog (8 built-in Ruflo types plus 52 original roles; at most 3
heavy agents run at once by default), resource-lane planning, and a
generic example ledger. Install by cloning this repo, copying it
into your agent's skills directory, installing Ruflo from
ruvnet/ruflo, and running the dry-run example above. Without an LLM
API key, Ruflo only records and routes; it does not execute work.
Ruflo (ruvnet, MIT) is not redistributed here.

## Lisensi

MIT, lihat `LICENSE`. Kode orisinal skill ini boleh dipakai, diubah,
dan didistribusikan dengan menyertakan pemberitahuan lisensi.
