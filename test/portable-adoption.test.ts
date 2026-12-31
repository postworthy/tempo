import { spawnSync } from 'node:child_process';
import {
  chmodSync,
  cpSync,
  lstatSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  readdirSync,
  readlinkSync,
  realpathSync,
  rmSync,
  symlinkSync,
  writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

import { afterEach, describe, expect, it } from 'vitest';

const installer = resolve('scripts/install-portable.sh');
const source = resolve('.agents/skills');
const skills = readdirSync(source).sort();
const workspaces: string[] = [];

function fixture() {
  const root = mkdtempSync(join(realpathSync(tmpdir()), 'tempo install-'));
  workspaces.push(root);
  const target = join(root, 'skills');
  const tools = join(root, 'tools');
  mkdirSync(target);
  mkdirSync(tools);
  writeFileSync(join(root, 'AGENTS.md'), '# Project instructions\n');
  writeFileSync(join(target, 'other'), 'keep');
  for (const tool of ['git', 'node', 'pnpm', 'curl']) {
    const file = join(tools, tool);
    writeFileSync(file, '#!/bin/sh\nexit 99\n');
    chmodSync(file, 0o755);
  }
  function run(...args: string[]) {
    return spawnSync('bash', [installer, '--target', target, ...args], {
      cwd: root,
      encoding: 'utf8',
      env: { ...process.env, PATH: tools + ':' + process.env.PATH },
    });
  }
  return { root, target, tools, run };
}

function snapshot(dir: string): string[] {
  return readdirSync(dir)
    .sort()
    .flatMap((name) => {
      const file = join(dir, name);
      const info = lstatSync(file);
      if (info.isSymbolicLink()) return ['link ' + name + ' ' + readlinkSync(file)];
      if (info.isDirectory())
        return [name + '/', ...snapshot(file).map((entry) => name + '/' + entry)];
      return [name + ' ' + readFileSync(file, 'base64')];
    });
}

afterEach(() => {
  for (const root of workspaces.splice(0)) rmSync(root, { recursive: true, force: true });
});

describe('offline skills-only installation', () => {
  it.each(skills)('installs %s alone, without project scaffolding', (name) => {
    const { root, run, target } = fixture();
    const result = run('--skill', name);
    expect(result.status, result.stderr).toBe(0);
    expect(readdirSync(root).sort()).toEqual(['AGENTS.md', 'skills', 'tools']);
    expect(readFileSync(join(root, 'AGENTS.md'), 'utf8')).toEqual('# Project instructions\n');
    expect(readdirSync(target).sort()).toEqual(['other', name]);
    expect(snapshot(join(target, name))).toEqual(snapshot(join(source, name)));
  });

  it('can add all remaining packages and rerun without changing the installed trees', () => {
    const { target, run } = fixture();
    expect(run('--skill', skills[0], '--skill', skills[1]).status).toBe(0);
    expect(readdirSync(target).sort()).toEqual(['other', ...skills.slice(0, 2)]);
    expect(run().status).toBe(0);
    expect(readdirSync(target).sort()).toEqual(['other', ...skills]);
    const before = snapshot(target);
    const again = run();
    expect(again.status).toBe(0);
    expect(again.stdout.match(/unchanged /g)).toHaveLength(skills.length);
    expect(snapshot(target)).toEqual(before);
  });

  it('adds application security without updating a customized execution skill', () => {
    const { target, run } = fixture();
    const existing = 'tempo-execute-goal';
    const added = 'tempo-application-security';
    expect(run('--skill', existing).status).toBe(0);
    const path = join(target, existing, 'SKILL.md');
    writeFileSync(path, readFileSync(path, 'utf8') + '\nLocal handoff policy.\n');
    const before = snapshot(join(target, existing));
    expect(run('--skill', added).status).toBe(0);
    expect(snapshot(join(target, existing))).toEqual(before);
    expect(snapshot(join(target, added))).toEqual(snapshot(join(source, added)));
    const installed = snapshot(target);
    expect(run().status).toBe(1);
    expect(snapshot(target)).toEqual(installed);
  });

  it('rejects old adoption options, missing targets, duplicates, invalid and unknown names', () => {
    const { root, run } = fixture();
    const before = snapshot(root);
    for (const args of [
      ['--verify-command', 'true'],
      ['--skill', '../tempo-plan-goal'],
      ['--skill', 'tempo-unknown'],
      ['--skill', skills[0], '--skill', skills[0]],
      ['--skill'],
    ])
      expect(run(...args).status).toBe(1);
    expect(spawnSync('bash', [installer, '--target', join(root, 'missing')]).status).toBe(1);
    expect(snapshot(root)).toEqual(before);
  });

  it('preserves local and legacy files on a late preflight conflict', () => {
    const { root, target, run } = fixture();
    const name = skills[skills.length - 1];
    expect(run('--skill', name).status).toBe(0);
    const skillPath = join(target, name, 'SKILL.md');
    writeFileSync(skillPath, readFileSync(skillPath, 'utf8') + '\nlocal edits');
    mkdirSync(join(root, '.tempo'));
    writeFileSync(join(root, '.tempo', 'VERIFY_COMMAND'), 'custom-check');
    const before = snapshot(root);
    const conflict = run();
    expect(conflict.status).toBe(1);
    expect(conflict.stderr).toContain('Conflict:');
    expect(snapshot(root)).toEqual(before);
  });

  it('refuses links at target, parent, package and leaf paths', () => {
    const { root, target, run } = fixture();
    const alias = join(root, 'alias');
    symlinkSync(root, alias);
    for (const path of [alias, join(alias, 'skills')]) {
      expect(spawnSync('bash', [installer, '--target', path]).status).toBe(1);
    }
    symlinkSync(join(root, 'absent'), join(target, skills[0]));
    mkdirSync(join(target, skills[1]));
    symlinkSync(join(source, skills[1], 'SKILL.md'), join(target, skills[1], 'SKILL.md'));
    const before = snapshot(root);
    for (const name of skills.slice(0, 2)) expect(run('--skill', name).status).toBe(1);
    expect(snapshot(root)).toEqual(before);
  });

  it('rejects links and stray source assets before distributing them', () => {
    const { root, target } = fixture();
    const script = join(root, 'scripts/install-portable.sh');
    const pkg = join(root, '.agents/skills', skills[0]);
    cpSync(installer, script);
    cpSync(join(source, skills[0]), pkg, { recursive: true });
    const args = [script, '--target', target, '--skill', skills[0]];
    const before = snapshot(target);
    expect(spawnSync('bash', [script, '--target', target]).status).toBe(1);
    writeFileSync(join(pkg, '.secret'), 'fixture');
    expect(spawnSync('bash', args).status).toBe(1);
    rmSync(join(pkg, '.secret'));
    const orphan = join(pkg, 'references', 'orphan.md');
    writeFileSync(orphan, 'unrelated notes');
    expect(spawnSync('bash', args).status).toBe(1);
    rmSync(orphan);
    symlinkSync(join(root, 'AGENTS.md'), join(pkg, 'references', 'stray.md'));
    expect(spawnSync('bash', args).status).toBe(1);
    rmSync(join(pkg, 'references'), { recursive: true });
    expect(spawnSync('bash', args).status).toBe(1);
    expect(snapshot(target)).toEqual(before);
  });

  it('rolls back only newly created packages if copying fails', () => {
    const { root, tools, run } = fixture();
    expect(run('--skill', skills[0]).status).toBe(0);
    const stub = join(tools, 'cp');
    writeFileSync(stub, '#!/bin/sh\nexit 1\n');
    chmodSync(stub, 0o755);
    const before = snapshot(root);
    expect(run().status).toBe(1);
    expect(snapshot(root)).toEqual(before);
  });
});
