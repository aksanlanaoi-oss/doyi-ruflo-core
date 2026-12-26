# Paket portabel doyi-ruflo-core untuk armada CPU

Isi paket: skill `doyi-ruflo-core` lengkap (SKILL.md, scripts Python,
JavaScript, shell, katalog 60 peran, template dan contoh ledger).
Tanpa kredensial, tanpa token, tanpa suara pemilik, tanpa data pribadi.

Arsitektur jujurnya: subagent Muse adalah agent runtime Muse dan tidak
bisa disimpan atau dijalankan sebagai program di InstaBox atau Kaggle.
Yang disimpan di armada adalah berkas kerja ini dan mesin CPU-nya untuk
paket tugas render dan analisis. Doyi di Muse tetap koordinator yang
mengirim paket tugas, memantau, mengambil hasil, memverifikasi, dan
melapor ke Bos (pemilik).

Cara jalan di CPU Linux armada:

```bash
tar -xzf doyi-ruflo-core-paket.tar.gz
cd doyi-ruflo-core
python3 scripts/doyi_ruflo_plan.py --proyek ./ledger-contoh \
  --tugas '[{"peran":"editor video","judul":"Render contoh","bukti":"file hasil","lane":"kaggle cpu"}]'
node scripts/validasi_rencana.js references/contoh-ledger.json
node scripts/progres_ledger.js references/contoh-ledger.json
```

Script perencana, validator, progres, dan laporan jalan tanpa Ruflo
terinstall di armada. Wrapper `scripts/ruflo-aman.sh` hanya jalan bila
Ruflo 3.88.1 terinstall lokal di mesin itu; di armada, ledger bisa
dicatat sebagai JSON dulu dan disinkronkan Doyi sesudah hasil kembali.

Lane: ModelScope pertama untuk render umum, Kaggle CPU untuk paket
tugas CPU privat, InstaBox render-only Paused dengan backup memori yang
tidak boleh diubah atau dihapus, GPU hanya pekerjaan berat bila kuota
ada. Upload paket ini menunggu pilihan pemilik: kaggle, instabox, atau
keduanya.
