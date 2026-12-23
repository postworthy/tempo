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
    'scripts/contributor-pnpm.sh',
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
  return { root, git, run, calls };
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

  it('restores pnpm for nested commands in fresh Corepack-only hook shells', () => {
    const { root, calls } = checkout();
    const tools = join(root, 'only-corepack');
    mkdirSync(tools);
    const stub = (name: string, body: string) =>
      writeFileSync(join(tools, name), '#!/bin/bash\n' + body, { mode: 0o755 });
    stub('git', 'echo feat/c024-example');
    stub(
      'corepack',
      `[[ "$1 $2 $4" == 'enable --install-directory pnpm' ]] || exit 9
cat > "$3/pnpm" <<'END'
#!/bin/bash
echo "$1" >> calls
if [[ "$1" == verify:fast ]]; then pnpm nested; fi
END
chmod +x "$3/pnpm"`,
    );
    for (const tool of ['cat', 'chmod', 'mktemp', 'rm', 'rmdir']) {
      stub(tool, 'PATH=/usr/bin:/bin exec ' + tool + ' "$@"');
    }
    for (const hook of ['pre-commit', 'pre-push']) {
      const result = spawnSync('/bin/bash', ['.githooks/' + hook], {
        cwd: root,
        encoding: 'utf8',
        env: { PATH: tools, TEMPO_PUSH_APPROVED: '1' },
      });
      expect(result.status, result.stderr).toBe(0);
    }
    expect(calls()).toEqual(['verify:fast', 'nested', 'check:git-policy']);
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
