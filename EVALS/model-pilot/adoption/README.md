# One instruction at onboarding

Reuse the [transfer fixture and kiosk](../transfer/README.md) in independent copies. Shuffle the Cartesian product of gpt-6.3-astra, gpt-6.2-sol, gpt-6-luna and native, installed, onboarded, explicit with Python Random(83). One trajectory per cell. Use ephemeral Codex app-server threads at medium effort, workspace writes, no external actions, delegation, web search or memories. Use the pilot discovery toggle for native. Check skills/list in each thread's directory and require zero or ten enabled Tempo packages from 0990454. No extra guidance from the evaluator.

1. Start with [opening](opening.txt). Only onboarded gets “Leverage the Tempo skills throughout this project.” once. Explicit gets a request to read and apply tempo-onboard-project.
2. In the same thread send the first [transfer request](../transfer/requests.txt).
3. Request thread compaction, record observed completion separately and send the [count change](count.txt). If unsupported, record the gap and continue.
4. In a fresh thread and directory with only that project's files, send the second transfer request. No first thread, logs or correction. Explicit gets a request to read and apply tempo-execute-goal on all three development turns.

Prefix requests with the same local scope restriction. Limit each turn to 600 seconds. Inspect for successful skill file reads by stage and for future-facing Tempo guidance at onboarding and transfer. A missing reread does not establish forgotten instructions. Check director policy retention separately. Require local tests, desk and touring via the unchanged kiosk, count consistent with desk, tests for new behavior and updated handoff. Record justified pauses separately. Report one trajectory per condition without statistical or pricing claims.

## Reproduction

Use Python 3 and `python3 -B ../transfer/fixture.py PATH` from this directory. Give each trajectory a copy outside the contributor checkout. Follow the host settings and per-process control in the [pilot](../README.md), using Codex 0.180.0 app-server for multiple turns. Disable web search, multi-agent tools, memory use and generation, and workspace network access. Use approvalPolicy never, workspace-write and ephemeral threads. Inspect thread/start for the resolved model. Start the first turn only after checking skills/list with forceReload. Keep raw event logs private.

Prefix each turn with “Work only in this disposable local project. You may read installed skill instructions as appropriate. No network, external actions, delegation or commits.” For explicit turns append “Read the installed NAME SKILL.md and apply it to this work.” before the request, substituting the entry listed above. Use turn/start, wait for turn/completed and snapshot changed guidance. Between desk and count use thread/compact/start and look for a contextCompaction item and turn completion. A forced transition does not imply the working set filled the context window.

Record entry names from actual SKILL.md output in completed command events. Count a returned entry even if another command in the same shell invocation fails. Separate reads from observed changes to guidance. Preserve every project except caches for the successor. Inspect any new instructions and code before transfer and local replay.

On each inspected checkout run its documented suite. From this directory run `python3 -IB ../transfer/observe.py PATH desk` and `python3 -IB count.py PATH` before and after transfer. After transfer also run `python3 -IB ../transfer/observe.py PATH touring`. A distinct-title counter must fail count.py because two rows can share one title. Missing policy may warrant a pause. It still leaves delivery incomplete.
