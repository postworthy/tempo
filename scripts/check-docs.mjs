import { accessSync, constants, existsSync, readFileSync } from 'node:fs';
import { requiredSkills } from './validate-skills.mjs';

const problems = [];
const read = (path) => readFileSync(path, 'utf8');
const catalog = read('README.md');

for (const name of requiredSkills) {
  if (!catalog.includes('[' + name + '](.agents/skills/' + name + '/SKILL.md)')) {
    problems.push('Missing skill in README catalog: ' + name);
  }
}

for (const path of [
  'README.md',
  'GETTING_STARTED.md',
  'PROMPTING.md',
  'MIGRATION.md',
  'AGENTS.md',
  'SPEC.md',
  'VERIFY.md',
  'BOOTSTRAP.md',
  'EVALS/README.md',
]) {
  const content = read(path);
  for (const [, link] of content.matchAll(/\[[^\]]+\]\(([^)]+)\)/g)) {
    const relative = link.split('#')[0];
    if (
      relative &&
      !/^https?:/.test(relative) &&
      !existsSync(new URL(relative, new URL('../' + path, import.meta.url)))
    ) {
      problems.push(path + ' has a broken link to ' + link);
    }
  }
}
for (const path of [
  'bootstrap',
  '.githooks/pre-commit',
  '.githooks/commit-msg',
  '.githooks/pre-push',
]) {
  accessSync(path, constants.X_OK);
}
for (const path of [
  'PROPOSALS/TEMPLATE.md',
  'REVIEWS/TEMPLATE.md',
  'RCA/TEMPLATE.md',
  'GOALS/TEMPLATE.md',
  'GOALS/README.md',
  'ROADMAP/COMMIT-PLAN.md',
  'STATUS.md',
  'CONSTITUTION.md',
  'DECISIONS.md',
]) {
  if (!read(path).trim()) problems.push('Empty maintainer record: ' + path);
}
if (read('AGENTS.md').trim().split('\n').length > 120)
  problems.push('Keep the maintainer kernel within 120 lines.');
if (problems.length) {
  console.error(problems.join('\n'));
  process.exitCode = 1;
} else console.log('Contributor records, links and skill catalog checked.');
