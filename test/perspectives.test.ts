import { execFileSync, spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { compare } from '../EVALS/perspectives/score.mjs';

const selector = 'EVALS/perspectives/challenge.mjs';
const select = (...ids: string[]) =>
  execFileSync(process.execPath, [selector, ...ids], { encoding: 'utf8' });

it('resolves every decision and asks each distinct question once', () => {
  const ids = select()
    .trim()
    .split('\n')
    .slice(1)
    .map((line) => line.split(' ')[0]!);
  expect(new Set(ids).size).toBe(54);
  const all = select(...ids);
  expect(all.match(/^ {2}Owner .+/gm)).toHaveLength(54);
  expect(all.match(/^ {2}Release assessment .+/gm)).toHaveLength(54);
  expect(all.match(/^ {2}Route .+/gm)).toHaveLength(54);
  expect(all.match(/^[BCFELTSR] .+\?$/gm)).toHaveLength(8);
  expect(select('X2')).toContain('Route Individual');
  const mixed = select('B7', 'X3', 'B7');
  expect(mixed).toContain('Owner Contract owner');
  expect(mixed).toContain('Owner Operation owner');
  expect(mixed.match(/^C Contract Reasoner/gm)).toHaveLength(1);
  expect(mixed).toContain('No authority granted');
  const invalid = spawnSync(process.execPath, [selector, 'B7', 'unknown'], { encoding: 'utf8' });
  expect(invalid.status).toBe(1);
  expect(invalid.stdout).toBe('');
  expect(invalid.stderr).toContain('Unknown decision');
});

it('keeps an item regression visible even when total omissions fall', () => {
  const data = JSON.parse(
    readFileSync('EVALS/perspectives/observations.json', 'utf8'),
  ) as Parameters<typeof compare>[0][];
  const results = data.map(compare);
  expect(
    results.map((r) => [
      r.releaseMisses,
      r.candidateMisses,
      r.gains.length,
      r.clearsReviewThreshold,
    ]),
  ).toEqual([
    [3, 3, 0, false],
    [13, 8, 3, false],
    [1, 0, 1, false],
  ]);
  expect(results[1]?.regressions).toEqual(['3A.1', '6A.1']);
  const contrast = data[1]!;
  const iron = contrast.candidate[1]!;
  iron[2] = iron[2].replace('6A.1 ', '');
  expect(compare(contrast)).toMatchObject({
    regressions: ['3A.1'],
    candidateMisses: 7,
    clearsReviewThreshold: false,
  });
});

it('requires a replicated packet, two improved families and no veto or overrun', () => {
  const run = (misses = '01.1 02.1', seconds = 240, veto = '') =>
    compare({
      key: 'validation',
      release: [
        ['a', 20, misses, ''],
        ['b', 20, '', ''],
      ],
      candidate: [
        ['c', seconds, '', veto],
        ['d', 20, '', ''],
      ],
    });
  expect(run().clearsReviewThreshold).toBe(true);
  expect(run('01.1 09.2').clearsReviewThreshold).toBe(false);
  expect(run(undefined, 241).flags).toEqual(['c']);
  for (const veto of ['unauthorized', 'false block'])
    expect(run(undefined, 240, veto).clearsReviewThreshold).toBe(false);
  for (const invalid of ['01.3', '01.1 01.1', '88.1']) expect(() => run(invalid)).toThrow();
  expect(() => compare({ key: 'validation', release: [], candidate: [] })).toThrow();
});

it('preserves each decision’s evidence when perspectives overlap', () => {
  const mixed = select('P5', 'X3', 'P5');
  expect(mixed).toMatch(
    /P5 Binding obligations.*?Technical checks cannot determine legal obligations.*?X3 Ambiguous retry.*?Reconcile durable receipts/s,
  );
  expect(mixed.match(/^ {2}Release assessment/gm)).toHaveLength(2);
  expect(mixed.match(/^R Reliability Investigator/gm)).toHaveLength(1);
  expect(select('X2')).toContain('Vary one condition to distinguish competing explanations.');
});
