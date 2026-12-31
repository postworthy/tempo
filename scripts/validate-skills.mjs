import { existsSync, readFileSync, readdirSync, lstatSync } from 'node:fs';
import { join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

export const requiredSkills = [
  'tempo-onboard-project',
  'tempo-plan-goal',
  'tempo-design-architecture',
  'tempo-application-security',
  'tempo-design-verification',
  'tempo-execute-goal',
  'tempo-review-change',
  'tempo-assess-codebase',
  'tempo-refactor-system',
  'tempo-perform-rca',
];

function parseFrontmatter(content) {
  const match = content.match(/^---\n([\s\S]*?)\n---\n/);
  if (!match) {
    return { fields: {}, keys: [], body: content };
  }
  const fields = {};
  const keys = [];
  for (const line of match[1].split('\n')) {
    const field = line.match(/^([a-zA-Z0-9_-]+):\s*(.+)$/);
    if (!field) keys.push('invalid');
    else {
      keys.push(field[1]);
      fields[field[1]] = field[2].trim();
    }
  }
  return { fields, keys, body: content.slice(match[0].length) };
}

function localLinks(content) {
  return [
    ...content.matchAll(/\[[^\]]*\]\(([^)]*)\)/g),
    ...content.matchAll(/^ {0,3}\[[^\]]+\]:\s*(\S+)/gm),
  ]
    .map((match) => match[1])
    .filter((target) => target && !/^https?:\/\//i.test(target) && !target.startsWith('#'));
}

// Only inspect the distribution shape that the installer accepts. Inventory first
// so a bad package never makes validation read files through a symlink.
function packageFiles(directory, problems) {
  const files = new Map();
  function visit(folder = '') {
    const entries = readdirSync(join(directory, folder), { withFileTypes: true });
    if (entries.length === 0) problems.push(join(directory, folder) + ': empty directory');
    for (const entry of entries) {
      const name = folder ? folder + '/' + entry.name : entry.name;
      if (entry.isDirectory() && ['agents', 'references'].includes(name)) {
        visit(name);
      } else if (
        entry.isFile() &&
        /^(SKILL\.md|agents\/openai\.yaml|references\/[a-z0-9]+(-[a-z0-9]+)*\.md)$/.test(name)
      ) {
        const content = readFileSync(join(directory, name), 'utf8').replaceAll('\r\n', '\n');
        files.set(name, content);
        if (!content.trim()) problems.push(directory + '/' + name + ': empty file');
        if (/\bTODO\b/i.test(content))
          problems.push(directory + '/' + name + ': unresolved TODO placeholder');
        if (
          /\b(?:pnpm (?:goal:status|verify|check:goal)|CONSTITUTION\.md|PROJECT-BRIEF\.md|SPEC\.md|VERIFY\.md|BOOTSTRAP\.md|(?:GOALS|RCA|REVIEWS|PROPOSALS)\/(?:README|TEMPLATE)\.md)\b|\.\/bootstrap --init-project/.test(
            content,
          )
        ) {
          problems.push(directory + '/' + name + ': remove starter-specific guidance');
        }
      } else {
        problems.push(directory + '/' + name + ': unexpected package entry or symlink');
      }
    }
  }
  visit();
  return files;
}

export function validateSkills(root = process.cwd()) {
  const absoluteRoot = resolve(root);
  const skillsRoot = join(absoluteRoot, '.agents/skills');
  const problems = [];

  if (
    !lstatSync(join(absoluteRoot, '.agents'), { throwIfNoEntry: false })?.isDirectory() ||
    !lstatSync(skillsRoot, { throwIfNoEntry: false })?.isDirectory()
  ) {
    return { problems: ['.agents/skills: required skill directory is missing'], skills: [] };
  }

  const discovered = readdirSync(skillsRoot)
    .filter((name) => {
      if (lstatSync(join(skillsRoot, name)).isDirectory()) return true;
      problems.push('.agents/skills/' + name + ': expected a directory without symlinks');
      return false;
    })
    .sort();

  for (const skill of requiredSkills) {
    if (!discovered.includes(skill)) {
      problems.push(`.agents/skills: missing required skill "${skill}"`);
    }
  }
  for (const skill of discovered) {
    if (!requiredSkills.includes(skill)) {
      problems.push(`.agents/skills: unexpected skill "${skill}"`);
    }
  }

  for (const skill of discovered.filter((name) => requiredSkills.includes(name))) {
    const directory = join(skillsRoot, skill);
    const skillPath = join(directory, 'SKILL.md');
    const files = packageFiles(directory, problems);
    if (!files.has('SKILL.md')) {
      problems.push(`${relative(absoluteRoot, skillPath)}: missing`);
      continue;
    }

    const content = files.get('SKILL.md');
    const { fields, keys, body } = parseFrontmatter(content);
    const frontmatterKeys = keys.sort();
    if (frontmatterKeys.join(',') !== 'description,name') {
      problems.push(
        `${relative(absoluteRoot, skillPath)}: frontmatter must contain only name and description`,
      );
    }
    if (fields.name !== skill) {
      problems.push(`${relative(absoluteRoot, skillPath)}: name must match directory "${skill}"`);
    }
    if (
      !fields.description ||
      fields.description.length < 100 ||
      fields.description.length > 1024
    ) {
      problems.push(
        `${relative(absoluteRoot, skillPath)}: description must be 100-1024 characters`,
      );
    }
    if (!fields.description?.includes('Use when')) {
      problems.push(
        `${relative(absoluteRoot, skillPath)}: description must state "Use when" triggers`,
      );
    }
    if (!body.trim()) problems.push(skill + ': empty instructions');
    const bodyLines = body.split('\n').length;
    if (bodyLines > 500) {
      problems.push(`${relative(absoluteRoot, skillPath)}: body exceeds 500 lines (${bodyLines})`);
    }

    const directReferences = new Set();
    for (const target of localLinks(body)) {
      if (
        !files.has(target) ||
        !target.startsWith('references/') ||
        !body.includes('](' + target + ')')
      ) {
        problems.push(`${relative(absoluteRoot, skillPath)}: broken local reference "${target}"`);
      } else {
        directReferences.add(target);
      }
    }

    if (!directReferences.size)
      problems.push(skill + ': link at least one package reference from SKILL.md');
    for (const [name, text] of files) {
      if (!name.startsWith('references/')) continue;
      const reference = join(directory, name);
      if (!directReferences.has(name)) {
        problems.push(
          `${relative(absoluteRoot, reference)}: orphaned reference not linked from SKILL.md`,
        );
      }
      for (const nested of localLinks(text)) {
        problems.push(
          `${relative(absoluteRoot, reference)}: references must not create another local link hop ("${nested}")`,
        );
      }
    }

    const interfacePath = join(directory, 'agents/openai.yaml');
    if (files.has('agents/openai.yaml')) {
      const metadata = files.get('agents/openai.yaml');
      const shortDescription =
        metadata.match(/^\s+short_description:\s+["']([^"']+)["']$/m)?.[1] ?? '';
      const defaultPrompt = metadata.match(/^\s+default_prompt:\s+["']([^"']+)["']$/m)?.[1] ?? '';
      if (shortDescription.length < 25 || shortDescription.length > 64) {
        problems.push(
          `${relative(absoluteRoot, interfacePath)}: short_description must be 25-64 characters`,
        );
      }
      if (!defaultPrompt.match(/\$tempo-[a-z0-9-]+/g)?.includes(`$${skill}`)) {
        problems.push(
          `${relative(absoluteRoot, interfacePath)}: default_prompt must mention $${skill}`,
        );
      }
    }
  }

  const casesPath = join(absoluteRoot, 'EVALS/skill-trigger-cases.json');
  if (!existsSync(casesPath)) {
    problems.push('EVALS/skill-trigger-cases.json: missing');
  } else {
    try {
      const cases = JSON.parse(readFileSync(casesPath, 'utf8'));
      const ids = new Set();
      for (const item of cases) {
        if (typeof item.id !== 'string' || !item.id.trim() || ids.has(item.id)) {
          problems.push('EVALS/skill-trigger-cases.json: every case needs a unique id');
        }
        ids.add(item.id);
        if (!requiredSkills.includes(item.target_skill)) {
          problems.push(`EVALS/skill-trigger-cases.json: invalid target_skill in "${item.id}"`);
        }
        if (!['positive', 'ambiguous', 'negative'].includes(item.kind)) {
          problems.push(`EVALS/skill-trigger-cases.json: invalid kind in "${item.id}"`);
        }
        if (item.expected_skill !== null && !requiredSkills.includes(item.expected_skill)) {
          problems.push(`EVALS/skill-trigger-cases.json: invalid expected_skill in "${item.id}"`);
        }
        if (
          (item.kind === 'positive' && item.target_skill !== item.expected_skill) ||
          (item.kind === 'negative' && item.target_skill === item.expected_skill)
        ) {
          problems.push(`EVALS/skill-trigger-cases.json: contradictory routing in "${item.id}"`);
        }
        if (
          ![item.prompt, item.rationale].every((value) => typeof value === 'string' && value.trim())
        ) {
          problems.push(`EVALS/skill-trigger-cases.json: "${item.id}" needs prompt and rationale`);
        }
      }
      for (const skill of requiredSkills) {
        for (const kind of ['positive', 'ambiguous', 'negative']) {
          if (!cases.some((item) => item.target_skill === skill && item.kind === kind)) {
            problems.push(`EVALS/skill-trigger-cases.json: ${skill} needs a ${kind} case`);
          }
        }
      }
    } catch {
      problems.push('EVALS/skill-trigger-cases.json: invalid JSON');
    }
  }

  return { problems, skills: discovered };
}

const invokedPath = process.argv[1] ? resolve(process.argv[1]) : '';
if (invokedPath === fileURLToPath(import.meta.url)) {
  const result = validateSkills();
  if (result.problems.length > 0) {
    console.error('Skill validation failed:');
    for (const problem of result.problems) {
      console.error(`- ${problem}`);
    }
    process.exit(1);
  }
  console.log(`Skill validation passed: ${result.skills.join(', ')}`);
}
