# Tabel lane sumber daya — contoh generik

Sesuaikan angka dengan mesin pengguna; jangan menganggap contoh ini
kapasitas sesi nyata.

| Lane | Contoh RAM | Cocok untuk | Catatan |
|---|---|---|---|
| lokal | 8 GB | koordinasi, tugas ringan-sedang, verifikasi | antrean wajib bila RAM sempit |
| cpu cloud | 16 GB | analisis dan render CPU | sesi cloud tidak persisten, pakai checkpoint |
| cpu cloud besar | 32 GB | tugas CPU berat bersamaan | hitung batas aman 70% RAM |
| gpu | tergantung kartu | render/simulasi GPU berat | cek kuota dan biaya dulu |

Aturan: maksimal 3 agent berat bersamaan sebagai bawaan aman, total
estimasi RAM pekerja bersamaan tidak melebihi sekitar 70% RAM lane,
tugas super berat dipecah chunk dengan checkpoint dan diverifikasi
per chunk sebelum digabung.
