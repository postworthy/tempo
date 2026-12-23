import { execFileSync } from 'node:child_process';
import { mkdtempSync, realpathSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const stage = mkdtempSync(join(realpathSync(tmpdir()), 'tempo-distribution-'));
try {
  execFileSync('bash', ['scripts/install-portable.sh', '--target', stage], { stdio: 'inherit' });
  execFileSync('diff', ['-qr', '.agents/skills', stage], { stdio: 'inherit' });
} finally {
  rmSync(stage, { recursive: true, force: true });
}
