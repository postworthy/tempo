import {
  appendFileSync,
  cpSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  rmSync,
  symlinkSync,
  writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { requiredSkills, validateSkills } from '../scripts/validate-skills.mjs';

const roots: string[] = [];
afterEach(() => {
  for (const root of roots.splice(0)) rmSync(root, { recursive: true, force: true });
});

function fixture() {
  const root = mkdtempSync(join(tmpdir(), 'tempo-catalog-'));
  roots.push(root);
  const skill = join(root, '.agents/skills/tempo-plan-goal');
  const cases = join(root, 'EVALS/skill-trigger-cases.json');
  cpSync('.agents/skills', join(root, '.agents/skills'), { recursive: true });
  cpSync('EVALS/skill-trigger-cases.json', cases);
  return { root, skill, cases };
}

describe('standalone distribution contracts', () => {
  it('validates all nine packages without any host interface files', () => {
    const { root } = fixture();
    for (const name of requiredSkills) {
      rmSync(join(root, '.agents/skills', name, 'agents'), { recursive: true, force: true });
    }
    const result = validateSkills(root);
    expect(result.skills).toHaveLength(9);
    expect(result.problems).toEqual([]);
  });

  it('rejects duplicate frontmatter even when a later value is correct', () => {
    const { root, skill } = fixture();
    const path = join(skill, 'SKILL.md');
    writeFileSync(
      path,
      readFileSync(path, 'utf8').replace(
        'name: tempo-plan-goal',
        'name: other\nname: tempo-plan-goal',
      ),
    );
    expect(validateSkills(root).problems.join('\n')).toContain('frontmatter');
  });

  it('refuses a reference to a real sibling package', () => {
    const { root, skill } = fixture();
    appendFileSync(join(skill, 'SKILL.md'), '\n[External](../tempo-execute-goal/SKILL.md)');
    expect(validateSkills(root).problems.join('\n')).toContain('broken local reference');
  });

  it('refuses links and undeclared assets in the distributed tree', () => {
    const { root, skill } = fixture();
    mkdirSync(join(skill, 'references'), { recursive: true });
    symlinkSync('../SKILL.md', join(skill, 'references/escape.md'));
    appendFileSync(join(skill, 'SKILL.md'), '\n[Escape](references/escape.md)');
    writeFileSync(join(skill, 'extra.txt'), 'unexpected');
    const errors = validateSkills(root).problems.join('\n');
    expect(errors).toContain('references/escape.md: unexpected');
    expect(errors).toContain('extra.txt: unexpected');
  });

  it('detects starter-only commands in otherwise valid references', () => {
    const { root, skill } = fixture();
    writeFileSync(join(skill, 'references/prerequisite.md'), 'Run pnpm goal:status.');
    appendFileSync(join(skill, 'SKILL.md'), '\n[Preflight](references/prerequisite.md)');
    expect(validateSkills(root).problems.join('\n')).toContain('starter-specific guidance');
  });

  it('detects contradictory positive and negative trigger expectations', () => {
    const { root, cases } = fixture();
    const entries = JSON.parse(readFileSync(cases, 'utf8')) as {
      kind: string;
      expected_skill: string | null;
      target_skill: string;
    }[];
    for (const entry of entries) {
      if (entry.kind === 'negative') entry.expected_skill = entry.target_skill;
      if (entry.kind === 'positive') entry.expected_skill = null;
    }
    writeFileSync(cases, JSON.stringify(entries));
    expect(
      validateSkills(root).problems.filter((issue) => issue.includes('contradictory routing')),
    ).toHaveLength(entries.filter((entry) => entry.kind !== 'ambiguous').length);
  });
});
