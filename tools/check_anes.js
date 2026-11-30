#!/usr/bin/env node
/*
 * Option-balance check for Forensic Medicine and Toxicology questions.
 *   node tools/check_fmt.js [--all]
 * Flags questions whose correct option stands out from the distractors by length
 * (a common give-away), and prints the spread of correct-answer positions.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map((m) => m[1])
  .filter((s) => s.includes('/data/') || s.endsWith('pmm.js'));
const ctx = { console };
ctx.window = ctx;
vm.createContext(ctx);
for (const s of scripts) vm.runInContext(fs.readFileSync(path.join(root, s), 'utf8'), ctx, { filename: s });
const PMM = ctx.PMM;
const fmt = new Set(PMM.chaptersOf('anes').map((c) => c.id));
const qs = PMM.questions.filter((q) => fmt.has(q.ch));
const plain = (h) => String(h).replace(/<[^>]+>/g, '').replace(/&[a-z]+;/g, 'x').trim();

let flagged = [];
const letters = {};
const perCh = {};
for (const q of qs) {
  perCh[q.ch] = (perCh[q.ch] || 0) + 1;
  letters['ABCDE'[q.ans]] = (letters['ABCDE'[q.ans]] || 0) + 1;
  const lens = q.opts.map((o) => plain(o).length);
  const c = lens[q.ans];
  const others = lens.filter((_, i) => i !== q.ans);
  const mean = others.reduce((a, b) => a + b, 0) / others.length;
  const maxO = Math.max(...others);
  if (q.opts.length !== 4) flagged.push(`${q.id}: ${q.opts.length} options`);
  else if (c > 1.35 * mean && c - mean > 12 && c > maxO) flagged.push(`${q.id}: correct ${c} chars vs mean ${mean.toFixed(0)} — ${plain(q.opts[q.ans]).slice(0, 70)}`);
}
console.log('ANES questions:', qs.length);
console.log('Per chapter:', Object.entries(perCh).map(([k, v]) => k + ':' + v).join('  '));
console.log('Correct letters:', JSON.stringify(letters));
console.log('Flagged:', flagged.length);
for (const f of (process.argv.includes('--all') ? flagged : flagged.slice(0, 40))) console.log('  ' + f);
