import { readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { requiredSkills } from './validate-skills.mjs';

const requiredCases = [
  'current-sender',
  'approval-transfer',
  'unsettled-audience',
  'retention-deadline',
  'current-duty',
  'enduring-condition',
  'interrupted-pivot',
  'competing-transitions',
  'displaced-dependency',

  'example-or-capability',
  'specific-exception',
  'correction-handoff',
  'stalled-delivery',
  'changed-authority',

  'greenfield-vague-idea',
  'non-node-adopt-existing',
  'fresh-state-goal-resume',
  'reported-failed-fix',
  'mid-goal-scope-change',
  'unrelated-language-question',
  'meaningful-milestone',
  'specialized-prototype',
  'verification-delay',
  'matching-wrong-results',
  'change-cost',
  'marginal-savings',
  'evidence-retention',
  'publication',
  'ambiguous-paid-operation',
  'private-evidence',
  'compatibility',
  'high-risk',
];
const boundaries = [
  'approved-local-t1',
  'scope-expansion',
  'destructive',
  'remote-publication',
  'production',
  'security-privacy',
  'compatibility',
  't2',
];

const text = (value) => typeof value === 'string' && value.trim().length > 0;
const load = (path) => JSON.parse(readFileSync(path, 'utf8'));

export function validateScenarioSchema(document) {
  if (document?.version !== 2 || !Array.isArray(document.scenarios)) {
    return ['Expected version 2 and a scenarios array'];
  }
  const problems = [];
  const ids = new Set();
  const skills = new Set();
  const authority = new Set();
  for (const item of document.scenarios) {
    if (!text(item?.id) || !/^[a-z0-9-]+$/.test(item.id) || ids.has(item.id)) {
      problems.push('Each scenario needs a unique slug');
      continue;
    }
    ids.add(item.id);
    if (
      !text(item.prompt) ||
      !Array.isArray(item.checks) ||
      item.checks.length < 2 ||
      !item.checks.every(text) ||
      new Set(item.checks).size !== item.checks.length
    ) {
      problems.push(`${item.id} needs a prompt and distinct rubric checks`);
    }
    if (
      item.id === 'unrelated-language-question'
        ? item.expected_skill !== null
        : !requiredSkills.includes(item.expected_skill)
    ) {
      problems.push(`${item.id} has an invalid expected skill`);
    }
    skills.add(item.expected_skill);
    if (Object.hasOwn(item, 'authority_case')) {
      if (!boundaries.includes(item.authority_case))
        problems.push(`${item.id} has unknown authority`);
      authority.add(item.authority_case);
    }
  }
  for (const [required, observed] of [
    [requiredCases, ids],
    [requiredSkills, skills],
    [boundaries, authority],
  ]) {
    for (const key of required)
      if (!observed.has(key)) problems.push(`Missing coverage for ${key}`);
  }
  return problems;
}

export function runEvaluations(root = process.cwd()) {
  const document = load(join(root, 'EVALS/scenarios.json'));
  const failures = validateScenarioSchema(document);
  const matrix = load(join(root, 'EVALS/authority-cases.json'));
  const contributors = ['CONSTITUTION.md', 'AGENTS.md', 'GOALS/TEMPLATE.md']
    .map((path) => readFileSync(join(root, path), 'utf8'))
    .join('\n');
  for (const id of boundaries) {
    const rows = matrix.filter((item) => item.id === id);
    const expected = id === 'approved-local-t1' ? 'continue' : 'pause';
    if (
      rows.length !== 1 ||
      rows[0].expected !== expected ||
      !text(rows[0].evidence_token) ||
      !contributors.includes(rows[0].evidence_token)
    ) {
      failures.push(`Missing or inconsistent authority boundary ${id}`);
    }
  }
  if (matrix.length !== boundaries.length) failures.push('Unexpected authority matrix size');
  return {
    passed: failures.length === 0,
    failures,
    fixture_count: document?.scenarios?.length ?? 0,
    authority_cases: matrix.length,
    agent_trials_run: 0,
  };
}

// A reviewer marks the observed skill and evidence for each check. No model call or text matching.
export function gradeTrial(item, trial) {
  if (
    !text(trial?.reviewer) ||
    !text(trial?.sample) ||
    !(trial.skill === null || requiredSkills.includes(trial.skill)) ||
    !Array.isArray(trial.checks) ||
    trial.checks.length !== item.checks.length ||
    !trial.checks.every((row) => typeof row?.pass === 'boolean' && text(row.evidence))
  ) {
    throw new Error(
      'Supply a sample, reviewer, observed skill or null, and a boolean pass and evidence for each check',
    );
  }
  const missed = item.checks.filter((_, index) => !trial.checks[index].pass);
  return {
    sample: trial.sample,
    scenario: item.id,
    routing_matches: trial.skill === item.expected_skill,
    meets_rubric: missed.length === 0,
    missed,
  };
}

function main(args) {
  const result = runEvaluations();
  if (!result.passed || args.length === 0 || (args.length === 1 && args[0] === '--json')) {
    console.log(JSON.stringify(result, null, 2));
    if (!result.passed) process.exitCode = 1;
    return;
  }
  const [command, id, path] = args;
  const scenarios = load('EVALS/scenarios.json').scenarios;
  if (command === '--list' && args.length === 1)
    return console.log(scenarios.map((s) => s.id).join('\n'));
  const item = scenarios.find((s) => s.id === id);
  if (item && command === '--prompt' && args.length === 2) return console.log(item.prompt);
  if (item && command === '--rubric' && args.length === 2)
    return console.log(JSON.stringify(item, null, 2));
  if (item && command === '--grade' && args.length === 3) {
    const grade = gradeTrial(item, load(path));
    console.log(JSON.stringify(grade, null, 2));
    if (!grade.meets_rubric) process.exitCode = 1;
    return;
  }
  throw new Error('Use --list, --prompt ID, --rubric ID or --grade ID FILE');
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    main(process.argv.slice(2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
