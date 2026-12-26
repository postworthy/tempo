import { readFileSync } from 'node:fs';

const read = (file) => readFileSync(new URL(file, import.meta.url), 'utf8');
const coverage = read('coverage.md');
const guide = read('challenge.md');

function rows(source, pattern) {
  const table = new Map();
  for (const line of source.split('\n')) {
    if (!line.startsWith('|')) continue;
    const [key, ...cells] = line
      .slice(1, -1)
      .split('|')
      .map((cell) => cell.trim());
    if (!pattern.test(key)) continue;
    if (table.has(key)) throw new Error(`Duplicate row ${key}`);
    table.set(key, cells);
  }
  return table;
}

const ids = /^[A-Z]\d+$/;
const decisions = rows(coverage, ids);
const routes = rows(guide, ids);
const questions = rows(guide, /^[A-Z]$/);
const names = new Map(
  Array.from(coverage.matchAll(/([A-Z]) = ([A-Za-z ]+)/g), ([, code, name]) => [code, name]),
);

function select(args) {
  if (!args.length || (args.length === 1 && args[0] === '--help')) {
    return [
      'Usage: node EVALS/perspectives/challenge.mjs [ID ...]',
      ...Array.from(decisions, ([id, [title]]) => `${id} ${title}`),
    ];
  }

  const lines = [];
  const lenses = new Set();
  for (const id of new Set(args)) {
    if (!decisions.has(id)) {
      console.error(`Unknown decision ${id}`);
      process.exitCode = 1;
      return [];
    }
    const [title, codes, , finding] = decisions.get(id);
    const [owner, route] = routes.get(id) ?? [];
    if (!owner || !route || !codes || !finding) throw new Error(`Incomplete decision ${id}`);
    lines.push(`${id} ${title} [${codes}]`, `  Route ${route}`, `  Owner ${owner}`);
    lines.push(`  Release assessment (533bf78) ${finding}`);
    for (const code of codes) lenses.add(code);
  }
  for (const code of lenses) {
    const [question] = questions.get(code) ?? [];
    if (!question || !names.has(code)) throw new Error(`Incomplete lens ${code}`);
    lines.push(`${code} ${names.get(code)} ${question}`);
  }
  lines.push(
    'Keep each effect with its owner. Use only questions that could change the decision. No authority granted.',
  );
  return lines;
}

for (const line of select(process.argv.slice(2))) console.log(line);
