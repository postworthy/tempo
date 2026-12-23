# VERIFY.md - Tempo Verification Contract

These checks govern maintenance of Tempo. A receiving project's own commands govern changes there.

## Canonical Verification Gate (Required)

From a fresh checkout run `./bootstrap`. For an existing contributor environment run `pnpm verify`. Use `./bootstrap --no-verify` when provisioning tools separately. During iteration use `pnpm verify:fast` and focused tests.

The full gate checks formatting, lint, types, contract headings, Markdown fences, contributor goals, documentation, package inventory, triggers, Git policy, regression tests and evaluation fixtures. The build installs the nine packages into an isolated directory and checks the resulting bytes. No product files are generated in a user's project.

- For failures, preserve evidence, identify the cause, isolate it, correct within scope and rerun. A reported failed fix requires RCA before another correction.
- Before public release or a dependency change run `pnpm audit:high`. Resolve or explicitly approve any high or critical advisory. No publication follows automatically.
- For installer or setup changes exercise both fresh and repeated setup, custom hooks, conflicts, symlinks and unrelated files. Verify an isolated clean primary branch and a compliant feature branch before merge.

## Behavioral evidence

`pnpm eval` validates evaluation materials offline. [Evaluation instructions](EVALS/README.md) describe trials. Fixture validation cannot establish model decisions. For behavior changes, record fresh-context prompts, available skills, observable decisions, comparisons, limitations and disagreements. For prompt changes check vague new work, existing-project discovery and changed scope. Require clear boundaries, grounded findings and no premature implementation. For release decisions inspect actual target-host behavior separately.

## Git Policy Gate (Required)

Run `pnpm check:git-policy`. For development preflight use `pnpm check:git-policy -- --require-feature-branch`. Clean primary checkout verification is supported. Hooks reject direct primary commits and validate change metadata. Hosted checks are optional. Before a local merge require a dated Review Record with exact commits, passing verification, acceptance evidence, rollback, safety assessment and explicit approval.
