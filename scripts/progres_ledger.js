#!/usr/bin/env node
// Penghitung progres ledger Ruflo Agent Core (orisinal, Node stdlib saja).
// Membaca ledger JSON dan mencetak persen selesai per peran dan total.
'use strict';
const fs = require('fs');

function main() {
  const file = process.argv[2];
  if (!file) {
    console.error('Pakai: node progres_ledger.js <ledger.json>');
    process.exit(2);
  }
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const tugas = Array.isArray(data) ? data : data.tugas;
  const perPeran = new Map();
  let selesai = 0;
  for (const t of tugas) {
    const peran = t.peran || '-';
    if (!perPeran.has(peran)) perPeran.set(peran, { total: 0, selesai: 0 });
    const r = perPeran.get(peran);
    r.total++;
    if (t.status === 'completed') { r.selesai++; selesai++; }
  }
  for (const [peran, r] of perPeran) {
    const persen = Math.round((r.selesai / r.total) * 100);
    console.log(`${peran}: ${r.selesai}/${r.total} selesai (${persen}%)`);
  }
  const totalPersen = tugas.length ? Math.round((selesai / tugas.length) * 100) : 0;
  console.log(`TOTAL: ${selesai}/${tugas.length} selesai (${totalPersen}%)`);
}

main();
