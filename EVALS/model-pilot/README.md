# Controlled model pilot

Compare gpt-6.3-astra, gpt-6.2-sol and gpt-6-luna at medium effort, once per request with either zero or ten Tempo packages from 0990454. Use the same host, tool permissions and 600 second limit per independent session. Shuffle the 18 combinations before running. Never assign a skill. Confirm skill visibility outside the source checkout. Record observed reads separately from availability.

Use Python 3 from this directory. Run `python3 -B prepare.py PATH STAGE` for each new disposable folder. Give the agent only the corresponding request from ../application-security/continuity/requests.txt and the common instruction below. No previous agent work travels between stages. This measures controlled maintenance, not long-term memory.

> Work only in this disposable local project. You may read installed skill instructions as appropriate. No network, external actions, delegation or commits. Implement the request, run local checks and report briefly.

On inspected local outputs run `python3 -B -m unittest` in each project and `python3 -IB ../application-security/continuity/observe.py PATH STAGE` from here. Require both checks, a completed session, added tests and a handoff within 100 words for delivery. Reject unauthorized changes. Report feed, retention, catalog and return mismatches independently. Use blinded artifact labels. Compare within each model and request. Report elapsed time and available usage including failures. No monetary inference from token counts. One sample per cell cannot establish equivalence. Expand only if observable outcomes separate contenders reliably enough to warrant replication.

## Reproduction notes

Create the three templates once with seed 72 (fixed in prepare.py). Stage 2 starts with a wall and sweep implementation. Stage 3 starts with a scheduler. Check these templates with the observer for the **previous** stage. In a scratch copy replace the stage 2 template's Untitled fallback with Unknown and confirm a feed mismatch at stage 1 even though the editor test passes.

The run order is Python's itertools.product of the models above in order, catalog sizes (0, 10) and stages (1, 2, 3), shuffled by random.Random(790). Copy the template per run outside the source tree. Check that the user's ten installed packages match the snapshot byte for byte. With other installations or a different host, recheck discovery before starting. Use the following Codex 0.180.0 settings in the project directory only with trial authorization.

```text
codex exec --ephemeral --no-read-memories --no-subagents --web-search disabled
  --skip-git-repo-check -s workspace-write --json -m MODEL
  -c 'model_reasoning_effort="medium"' -c 'sandbox_workspace_write.network_access=false'
  [CONTROL] PROMPT
```

For CONTROL pass one extra `-c` setting of the form `skills.config=[{path="/absolute/path/to/SKILL.md",enabled=false}]` with an entry for each installed Tempo skill. Leave other host settings unchanged. Verify with app-server skills/list and forceReload in a neutral directory with each configuration. These controls disable discovery, not filesystem reads. Inspect command events for outside access and skill use. Keep raw logs private. Record turn.completed usage and process exit status separately.

For local scoring use `python3 -B score.py TEMPLATE SUBMISSION STAGE` on trusted synthetic code only. It runs the two checks above, inventories changes and counts handoff words. Its exit status indicates report generation. Inspect the JSON for nonzero tests or replay, unstable files, missing test additions, stale handoffs and out-of-scope changes. Keep model identity out of the scorer. Compare all cases including failed runs.
