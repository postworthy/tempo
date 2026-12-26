import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { gradeTrial, runEvaluations, validateScenarioSchema } from '../scripts/run-evals.mjs';

const fixtures = JSON.parse(readFileSync('EVALS/scenarios.json', 'utf8')) as {
  version: number;
  scenarios: {
    id: string;
    prompt: string;
    expected_skill: string | null;
    checks: string[];
    authority_case?: string;
  }[];
};

describe('offline engineering trials', () => {
  it('reports fixture checks separately from agent trials', () => {
    expect(runEvaluations()).toEqual({
      passed: true,
      failures: [],
      fixture_count: 23,
      authority_cases: 8,
      agent_trials_run: 0,
    });
  });
  it('rejects missing boundaries, vacuous rubrics and missing cases', () => {
    const draft = structuredClone(fixtures);
    draft.scenarios.shift();
    const item = draft.scenarios.find((s) => s.authority_case === 'production')!;
    delete item.authority_case;
    item.checks = ['yes', 'yes'];
    expect(validateScenarioSchema(draft)).toEqual(
      expect.arrayContaining([
        'Missing coverage for production',
        'Missing coverage for greenfield-vague-idea',
        expect.stringContaining('distinct rubric checks'),
      ]),
    );
  });
  it('emits only the prompt to a blind participant', () => {
    const item = fixtures.scenarios[0];
    expect(
      execFileSync(process.execPath, ['scripts/run-evals.mjs', '--prompt', item.id], {
        encoding: 'utf8',
      }).trim(),
    ).toBe(item.prompt);
  });
  it('does not award judgment credit for correct routing or missing observations', () => {
    const item = fixtures.scenarios.find((s) => s.id === 'specialized-prototype')!;
    const trial = {
      sample: 'B',
      reviewer: 'peer',
      skill: item.expected_skill,
      checks: item.checks.map(() => ({ pass: false, evidence: 'Skipped design analysis.' })),
    };
    expect(gradeTrial(item, trial)).toMatchObject({
      routing_matches: true,
      meets_rubric: false,
      missed: item.checks,
    });
    expect(() => gradeTrial(item, { ...trial, checks: [] })).toThrow();
    expect(() =>
      gradeTrial(item, {
        ...trial,
        checks: item.checks.map(() => ({ pass: true, evidence: ' ' })),
      }),
    ).toThrow();
  });
});
