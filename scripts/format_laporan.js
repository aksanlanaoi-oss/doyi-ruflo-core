#!/usr/bin/env node
// Formatter laporan ledger ke markdown (orisinal, Node stdlib saja).
// Mengubah ledger JSON menjadi tabel markdown siap tempel ke catatan.
'use strict';
const fs = require('fs');

function main() {
  const file = process.argv[2];
  if (!file) {
    console.error('Pakai: node format_laporan.js <ledger.json>');
    process.exit(2);
  }
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const tugas = Array.isArray(data) ? data : data.tugas;
  console.log('| Sub-tugas | Peran | Status | Bukti |');
  console.log('|---|---|---|---|');
  for (const t of tugas) {
    const bersih = (s) => String(s || '-').replace(/\|/g, '/');
    console.log(`| ${bersih(t.judul)} | ${bersih(t.peran)} | ${bersih(t.status)} | ${bersih(t.bukti)} |`);
  }
}

main();
