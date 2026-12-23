# Contributor setup

Run `./bootstrap` in a clone of Tempo to develop the skills and their evaluation tools.
For a skill installation, follow the [README](README.md). Existing starter users can
consult [migration guidance](MIGRATION.md).

## Requirements

Use Bash, an existing Git checkout and pnpm 9. For Node.js use 20.x from
20.19, 22.x from 22.13, or 24 and later. The package's minimum check alone
does not cover gaps in the supported ESLint versions of Node.js.
The release qualification used Node.js 24.0.1 and pnpm 9.0.0. If pnpm is missing and
Corepack is available, bootstrap creates temporary shims for the pinned release.
It leaves system settings alone. A cold install may download tools and dependencies.

## What runs

1. Check the checkout, tool versions and Git hook configuration.
2. Set repository-local `core.hooksPath` to `.githooks`. If a custom hook path is in use,
   inspect it with `git config --show-origin --get core.hooksPath` and reconcile
   both sets of checks before selecting the Tempo path.
3. Install contributor dependencies with `pnpm install --frozen-lockfile`.
4. Run `pnpm verify`. Use `./bootstrap --no-verify` to defer verification during setup.

You can rerun setup safely. If you rely on Corepack without pnpm on PATH, rerun
`./bootstrap` for full verification. The hooks also create temporary shims
so nested package scripts work in a fresh shell.
Legacy project initialization, scan and adoption flags exit before setup.
