# Tabel lane sumber daya — Doyi + Ruflo

Angka dari catatan fleet pemilik, perlu dicek ulang saat lane dipakai.
Ini bukan jaminan sesi: kuota, antrean, dan batas sesi bisa berubah.

| Lane | CPU | RAM | Cocok untuk | Catatan |
|---|---|---|---|---|
| Lokal Muse | terbatas, sekitar 1,5 core efektif untuk render | sekitar 7,8 GB | koordinasi, tugas ringan-sedang, verifikasi | RAM sering sempit, antrean wajib |
| InstaBox | 4 vCPU | sekitar 8 GB | render CPU, paket tugas | render-only, Paused, backup memori tidak boleh diubah |
| Kaggle CPU | 4 vCPU | 31 GiB | paket tugas CPU privat, batch berat | sesi tidak persisten selamanya, checkpoint wajib |
| ModelScope | 8-core | 32 GB | render umum pertama, batch besar | captcha bisa menghalangi, cek dulu |
| GPU berat | T4/A10 sesuai lane | VRAM terpisah | Cycles final, simulasi, encode besar | hanya tugas berat khusus, cek kuota dan lapor dulu |

## Kelas kebutuhan sub-tugas

| Kelas | Estimasi RAM | Estimasi CPU | Contoh |
|---|---|---|---|
| ringan | 0,5 GB | 0,5 core | caption, validasi, laporan |
| sedang | 2 GB | 1 core | edit klip pendek, analisis frame |
| berat | 6 GB | 2 core | render segmen, transkripsi batch kecil |
| super berat | 12 GB | 4 core | render animasi panjang, analisis video besar |

## Aturan paralel aman

Total estimasi RAM pekerja yang berjalan bersamaan tidak melebihi
sekitar 70% RAM lane; sisanya cadangan sistem dan lonjakan. Di lokal
7,8 GB itu berarti satu pekerja berat saja sudah penuh. Di Kaggle
31 GiB, tiga pekerja berat 6 GB masih di bawah 70% dan lega. Di
ModelScope 32 GB serupa dengan CPU lebih banyak.

Batas jujurnya: RAM besar Kaggle dan ModelScope memang memungkinkan
beberapa pekerja CPU berat bersamaan di dalam satu sesi, jauh lebih lega
dari lokal. Tapi subagent Muse tetap koordinator di Muse, dan sesi
Kaggle/InstaBox tidak persisten selamanya. Karena itu tugas super berat
dipecah chunk dengan checkpoint: hasil per chunk disimpan dan
diverifikasi sebelum digabung, ledger Ruflo mencatat chunk mana yang
sudah selesai agar bisa resume bila sesi berhenti.
