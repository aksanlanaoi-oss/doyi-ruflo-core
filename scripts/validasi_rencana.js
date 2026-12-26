#!/usr/bin/env node
// Validator rencana tugas JSON Ruflo Agent Core (orisinal, Node stdlib saja).
// Memeriksa tiap sub-tugas punya peran, judul, dan bukti selesai;
// memperingatkan judul ambigu dan peran di luar peta routing koordinator.
'use strict';
const fs = require('fs');

const path = require('path');
let PERAN_SAH = ['coder', 'reviewer', 'researcher', 'tester',
  'editor video', 'analis iklan', 'penulis', 'koordinator'];
try {
  const katalog = JSON.parse(fs.readFileSync(
    path.join(__dirname, '..', 'references', 'katalog-60-peran.json'), 'utf8'));
  PERAN_SAH = katalog.peran.map((k) => k.nama.toLowerCase());
} catch (e) { /* katalog tidak ada, pakai daftar dasar */ }

function main() {
  const file = process.argv[2];
  if (!file) {
    console.error('Pakai: node validasi_rencana.js <rencana.json>');
    process.exit(2);
  }
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const tugas = Array.isArray(data) ? data : data.tugas;
  if (!Array.isArray(tugas) || tugas.length === 0) {
    console.error('Tidak valid: rencana harus list sub-tugas tidak kosong.');
    process.exit(1);
  }
  let masalah = 0;
  tugas.forEach((t, i) => {
    const label = `sub-tugas ${i + 1}`;
    if (!t.peran || !t.judul) {
      console.log(`${label}: TIDAK VALID, peran dan judul wajib ada.`);
      masalah++;
      return;
    }
    if (!PERAN_SAH.includes(String(t.peran).toLowerCase())) {
      console.log(`${label} '${t.judul}': peran '${t.peran}' di luar peta routing koordinator.`);
      masalah++;
    }
    if (!t.bukti) {
      console.log(`${label} '${t.judul}': belum ada bukti selesai, koordinator tidak bisa memverifikasi.`);
      masalah++;
    }
    if (String(t.judul).trim().split(/\s+/).length < 3) {
      console.log(`${label} '${t.judul}': judul terlalu kabur, perbaiki prompt-nya dulu.`);
      masalah++;
    }
  });
  if (masalah === 0) {
    console.log(`Rencana valid: ${tugas.length} sub-tugas, peran sah di katalog ${PERAN_SAH.length} peran, judul jelas, bukti selesai ada. Antrean maks 3 berjalan bersamaan.`);
  } else {
    console.log(`Rencana bermasalah: ${masalah} temuan dari ${tugas.length} sub-tugas.`);
  }
  process.exit(masalah === 0 ? 0 : 1);
}

main();
