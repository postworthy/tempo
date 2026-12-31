# Moving to standalone Tempo skills

Existing starter projects can keep their application, tooling, instructions, hooks, history and checks. The five original skill names remain available. Architecture design, verification design, codebase assessment and system refactoring are new independent choices.

## Add application security to an existing installation

To keep your existing nine skills unchanged and add only the specialist, run this from the new checkout with an existing skills directory.

```bash
bash scripts/install-portable.sh --target "/path/to/skills" --skill tempo-application-security
```

The new guidance inside other skills requires updating those packages separately. The installer stops on differing same-name folders. Compare in an empty directory first and preserve customizations. Removing the specialist from discovery leaves the other skills usable.

## Adopt incrementally

1. Record the Tempo revision you rely on, local skill customizations and where your agent loads skills. Preserve a recoverable copy of the existing installation in a private location outside skill discovery.
2. Choose a single skill to try. [Install](GETTING_STARTED.md#2-install-the-skill) it in an unused skills directory supported by your host. The redesigned installer targets an existing **skills directory**. Older repository initialization and governance installation procedures are retired. Use your pinned older revision if you still depend on that tooling.
3. Compare any existing same-name folder with the candidate. Identical installs can be repeated. When content differs, review local changes separately before authorizing replacement. Ensure the host resolves one intended copy of each name.
4. Test a read-only request in a familiar project. Check that the answer respects its actual commands and restrictions. Try a fresh session with existing project notes and confirm the agent identifies the current goal and unresolved approvals.
5. If results regress, restore the earlier discovery configuration or the preserved skill folders after reviewing any intervening edits. Keep existing application state and project records intact.

## Preserve the responsibilities

| Existing practice                                              | How to carry it forward                                                                                                                                         |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Constitution, contributor instructions, Git and release policy | Continue applying the project's rules, approval boundaries and branch protections. Change them only through the project's own process.                          |
| Setup, toolchain and reproducibility                           | Have onboarding discover existing setup procedures. Document gaps where the project normally records them.                                                      |
| Brief, specification and scope                                 | Use onboarding and planning to confirm intent and observable outcomes. Keep authoritative requirements in place.                                                |
| Proposals, architecture decisions and roadmap                  | Record design trade-offs and ordered work in existing project documents or issues.                                                                              |
| Goals and status                                               | Keep a short current handoff with branch, active milestone, authority, evidence, blockers and one next action. Mark superseded instructions and retain history. |
| Verification, review and rollback                              | Map risks to checks, retain required gates and preserve the reviewed revision, limitations and recovery procedure.                                              |
| Failure investigation                                          | Keep reproductions, causal evidence and preventive checks with the project's incident or defect records.                                                        |

An existing project may still require its original files and validators. Installing skills leaves those obligations in force. Keep private evidence in approved storage and share only a sanitized summary where permitted.
