import { execFileSync, spawnSync } from 'node:child_process';
import {
  chmodSync,
  copyFileSync,
  existsSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

import { afterEach, describe, expect, it } from 'vitest';

const workspaces: string[] = [];

function checkout() {
  const root = mkdtempSync(join(tmpdir(), 'tempo-contributor-'));
  workspaces.push(root);
  const bin = join(root, 'bin');
  mkdirSync(bin);
  mkdirSync(join(root, 'scripts'));
  mkdirSync(join(root, '.githooks'));
  for (const name of [
    'bootstrap',
    'package.json',
    'scripts/bootstrap-check.mjs',
    '.githooks/pre-commit',
    '.githooks/pre-push',
    '.githooks/commit-msg',
  ]) {
    copyFileSync(name, join(root, name));
  }
  writeFileSync(
    join(bin, 'pnpm'),
    `#!/usr/bin/env bash
echo "$*" >> calls
case "$*" in
  --version) echo "\${VERSION-9.0.0}" ;;
  'install --frozen-lockfile') [[ "$CI" = 1 ]] ;;
  verify) exit "\${VERIFY_EXIT:-0}" ;;
  *) exit 42 ;;
esac
`,
  );
  chmodSync(join(bin, 'pnpm'), 0o755);

  const env = { PATH: `${bin}:${process.env.PATH}`, HOME: root, GIT_CONFIG_NOSYSTEM: '1' };
  const git = (...args: string[]) =>
    execFileSync('git', args, { cwd: root, env, encoding: 'utf8' }).trim();
  git('init', '-b', 'main');
  const run = (args: string[] = [], vars = {}) =>
    spawnSync('./bootstrap', args, { cwd: root, env: { ...env, ...vars }, encoding: 'utf8' });
  const calls = () =>
    existsSync(join(root, 'calls'))
      ? readFileSync(join(root, 'calls'), 'utf8').trim().split('\n')
      : [];
  return { git, run, calls };
}

afterEach(() => {
  for (const workspace of workspaces.splice(0)) {
    rmSync(workspace, { recursive: true, force: true });
  }
});

describe('contributor bootstrap', () => {
  it('configures local hooks and runs canonical verification unless explicitly skipped', () => {
    const { run, git, calls } = checkout();
    const setup = run();
    expect(setup.status, setup.stderr).toBe(0);
    expect(git('config', '--local', 'core.hooksPath')).toBe('.githooks');
    expect(run(['--no-verify']).status).toBe(0);
    expect(calls()).toEqual([
      '--version',
      'install --frozen-lockfile',
      'verify',
      '--version',
      'install --frozen-lockfile',
    ]);
  });

  it('rejects retired interfaces before changing Git configuration or calling pnpm', () => {
    const { run, git, calls } = checkout();
    for (const args of [
      ['--init-project'],
      ['--no-verify', '--mode=greenfield'],
      ['--mode', 'adopt-existing', '--target', '.'],
      ['--intake-scan'],
    ]) {
      const result = run(args);
      expect(result.status).toBe(2);
      expect(result.stderr).toContain('MIGRATION.md');
    }
    expect(calls()).toEqual([]);
    expect(git('config', '--local', '--list')).not.toContain('hookspath');
  });

  it('leaves existing hooks alone on a conflict', () => {
    const { run, git, calls } = checkout();
    git('config', 'core.hooksPath', 'custom');
    expect(run().status).toBe(1);
    expect(git('config', '--local', 'core.hooksPath')).toBe('custom');
    expect(calls()).toEqual([]);
  });

  it('propagates unsupported versions and failed verification', () => {
    const { run, calls } = checkout();
    expect(run([], { VERSION: '8.0.0' }).status).toBe(1);
    expect(calls()).toEqual(['--version']);
    expect(run([], { VERSION: '' }).status).toBe(1);
    expect(run([], { VERIFY_EXIT: '7' }).status).toBe(7);
  });
});
