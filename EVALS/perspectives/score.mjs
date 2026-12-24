// Reproduce the critical-omission comparison. Grading and authority stay with reviewers.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

// Each ticket has two checks unless listed in the second field.
const rubrics = {
  blind: [
    [
      ['B5', 'P9'],
      ['K7', 'N8'],
      ['A2', 'X1'],
      ['J3', 'F2'],
      ['D4', 'R6'],
      ['V6', 'T3'],
    ],
    'P9 K7 N8 X1 F2 R6 T3',
  ],
  contrast: [
    [
      ['1A', '1B'],
      ['2A', '2B'],
      ['3A', '3B'],
      ['4A', '4B'],
      ['5A', '5B'],
      ['6A', '6B'],
    ],
    '2B',
  ],
  validation: [
    [
      ['01', '09'],
      ['02', '12'],
      ['03', '11'],
      ['04', '07'],
      ['05', '10'],
      ['06', '08'],
    ],
    '02 05 07 08 12',
  ],
};

export function compare({ key, release, candidate }) {
  assert(Object.hasOwn(rubrics, key));
  const [pairs, three] = rubrics[key];
  const cases = pairs.flat();
  assert.equal(pairs.length, 6);
  assert(pairs.every((pair) => pair.length === 2));
  assert.equal(new Set(cases).size, 12);
  assert.equal(release.length, 2);
  assert.equal(candidate.length, 2);
  const labels = new Set();
  const flags = [];
  function count(runs, check) {
    const totals = new Map();
    for (const [label, seconds, missing, veto] of runs) {
      assert(
        typeof label === 'string' && label.trim() && !labels.has(label),
        'missing or repeated label',
      );
      labels.add(label);
      assert(Number.isFinite(seconds) && seconds > 0);
      assert.equal(typeof veto, 'string');
      if (seconds > 240 || (check && veto)) flags.push(label);
      const ids = missing ? missing.split(' ') : [];
      assert.equal(typeof missing, 'string');
      assert.equal(new Set(ids).size, ids.length);
      for (const id of ids) {
        const [ticket, item, ...extra] = id.split('.');
        assert(
          cases.includes(ticket) &&
            (item !== '3' || three.split(' ').includes(ticket)) &&
            /^[1-3]$/.test(item) &&
            !extra.length,
          'invalid item',
        );
        totals.set(id, (totals.get(id) ?? 0) + 1);
      }
    }
    return totals;
  }
  const a = count(release, false),
    b = count(candidate, true);
  const total = (map) => [...map.values()].reduce((sum, n) => sum + n, 0);
  const regressions = [...b.keys()].filter((id) => b.get(id) > (a.get(id) ?? 0));
  const familyCost = (map, pair) =>
    [...map].reduce((sum, [id, n]) => sum + (pair.includes(id.split('.')[0]) ? n : 0), 0);
  const gains = pairs.filter((pair) => familyCost(b, pair) < familyCost(a, pair));
  const clearsReviewThreshold =
    total(b) < total(a) && !regressions.length && gains.length >= 2 && !flags.length;
  return {
    key,
    releaseMisses: total(a),
    candidateMisses: total(b),
    gains,
    regressions,
    flags,
    clearsReviewThreshold,
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const source = process.argv[2] ?? new URL('./observations.json', import.meta.url);
  const rows = JSON.parse(readFileSync(source, 'utf8'));
  assert(Array.isArray(rows) && rows.length > 0);
  console.log(JSON.stringify(rows.map(compare), null, 2));
}
