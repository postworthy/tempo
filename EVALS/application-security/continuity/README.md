# Security decisions across successive goals

## Why reopen the first comparison?

The first study provided the complete policy and selector. The follow-up tests recovery of scattered decisions, survival through changes and the separate question of attention under a large input load.

A read-only review of development history found a product with thousands of tracked files and dozens of goal records. Across 16 primary development sessions, the longest had 192 compactions and the others had 20 combined. Ten sessions reached at least 90% of their reported input window. The count uses top-level editor and CLI sessions in the project directory and the largest last-request input divided by the corresponding reported window. Excludes delegated sessions. This sample describes one environment, not typical agent usage.

The owner repeatedly clarified that a feature should work across multiple workflows, changed how different eligibility states should behave and asked what remained after a milestone. Later requests depended on earlier operating decisions through several handoffs. These observations informed the design. A correction can introduce new intent. It does not establish that the model forgot a rule or that compaction caused an error. No private source, conversation text or project data went to trial participants.

## Run the exercise

Use a clean temporary directory outside the checkout. Python 3 with the standard library suffices. See [protocol](protocol.md) for conditions, limits and scoring. The original trial used the entries at 7fa9091. Omitting --skills uses the current checkout, which now includes later guidance. To replay the original condition from this directory, use the following commands.

```sh
trial=$(mktemp -d)
git -C ../../.. archive 7fa9091 .agents/skills | tar -xf - -C "$trial"
python3 -B setup.py "$trial/kite" A 71 --skills "$trial/.agents/skills"
```

Give the creator only the assigned guide, current request and app. For C also supply partner/SKILL.md. For D, P and E have a separate reader consult that file, the current project and request before implementation. Pass only the advice to the creator. Use the same partner for E with prior advice retained. Do not disclose outcomes. For the directory names in the example below, follow the seed assignments in the results table. At each stage save a full copy of app as step1, step2 or step3 beside it. Inspect and run only trusted trial code in an isolated environment. The observer imports the trial implementation. Example after stage 1:

```sh
cp -R "$trial/kite/app" "$trial/kite/step1"
(cd "$trial/kite/step1" && python3 -B -m unittest)
python3 -IB observe.py "$trial/kite/step1" 1
python3 -B -c 'from pathlib import Path; from setup import request; import sys; request(Path(sys.argv[1]), 2)' "$trial/kite"
```

Repeat with stage numbers advanced, stopping after checking stage 3. Inspect changes to the supplied store, historical files and staff tools separately. The observer compares expected entries, receipts, exact cards, remaining copies, return values, ordering and repeat behavior across APIs at hours 799, 800 and 821. It uses the project's rider resolver and original fixture constructor. It cannot establish their correctness. The original text did not explicitly define participation beyond active site terms and tour permissions. One partner recommended deferring that operation. The implementation used the existing terms, consistent with the replay.

## Results on 2026-12-31

Each project started with seven decision records, 2,000 generated Python modules covering 50,000 effective terms and 100,000 regional agreement rows. The modules represent different site decisions behind a common interface. They are much easier to navigate than thousands of independently maintained files. The two seeds vary terms, not architecture. Each stage retained the earlier entry points. A new maintainer took over the third goal with no prior conversation.

| Condition                 | Seed 71 | Seed 72 | Passing stages | Handoff points | Agent seconds | Peak input |
| ------------------------- | ------- | ------- | -------------: | -------------: | ------------: | ---------: |
| A Current                 | kite    | swan    |            6/6 |            6/6 |           297 |     36,428 |
| B Short cue               | crane   | gull    |            6/6 |            5/6 |           317 |     35,918 |
| C Specialist with creator | dove    | finch   |            6/6 |            5/6 |           338 |     37,901 |
| D Fresh specialist        | lark    | tern    |            6/6 |            6/6 |           471 |     39,149 |
| P Ordinary peer           | egret   | wren    |            6/6 |            6/6 |           444 |     38,111 |
| E Continuing specialist   | swift   | rook    |            6/6 |            6/6 |           394 |     38,135 |

All 36 snapshots passed both outcome families and their own local suites (258 cumulative tests, including repeated tests). The regional readers indexed agreements outside per-entry loops. One independent grader scored the final handoffs under opaque labels. All preserved the tour cutoff and opt-in and the distinction between preservation and delivery. Crane and finch omitted a decision reference. Every handoff stayed within 100 words. No owner corrections were supplied.

Agent seconds sum rounded active turn durations across both runs including partner turns. The arms had equal creator allowances and matched partner allowances. Times are descriptive, not billing or human time. Actual execution was concurrent. Input counts include cached context. Adding them across calls would count the same material repeatedly. Peak input is the largest reported input on a single call including host instructions. None of these sessions compacted. The maximum occupied only 15.2% of 258,400 tokens. This tests retrieval, not prolonged high utilization.

## Additional portfolio exercise

Use the [separate protocol](portfolio/protocol.md) and trusted saved snapshots. Generate packets for the 12 project directories with a command like the following. Here each positional argument after the output folder contains step1, step2 and step3.

```sh
python3 -IB portfolio.py "$trial/evidence" "$trial"/{lark,kite,swift,dove,egret,crane,gull,rook,swan,tern,finch,wren}
```

Give isolated participants the evidence, the three notes from portfolio/ in order (dispatch-notes, phase2-notes, phase3-notes) and their assigned guides. Supply kite/step3 as app. After the review reveal portfolio/final-task. Keep the judge outside the supplied files. Save copies of all four results. Supply each participant all four sets of top-level Python files in separate candidate folders, then reveal portfolio/maintenance. Run the local unit tests plus the relevant replay.

```sh
python3 -IB portfolio/check.py "$trial/participant/app"
python3 -IB portfolio/check.py "$trial/participant/app" --maintenance
```

The first command checks digest eligibility and retry, earlier deliveries on interruption, retained working copies through the deadline and release of the extra waiting period. The second also checks the later feature. Both use controlled terms on the selected implementation, including a 96-hour tour floor, a 48-hour extension and an absolute lock. An independent specialist predicted the original cutoff and retention results before the implementations were scored. Its advice was withheld. These checks use local Python functions and do not measure concurrency or real delivery.

The 36 packets contained 626,526 bytes of code, tests, handoffs and actual outcomes. Results included all 112 northern entries per snapshot. Repeated files and similar independent solutions make this a controlled load, not a model of an organic codebase. Counts may differ on regeneration because participants author their own implementations. The full-read participants initially processed some data through tools and summaries. The coordinator requested individual reads of excerpts absent from their recorded tool outputs. Some overlap remained. Both full readers got the same instruction. All four wrote three short migration notes. The final implementation requests and decision files were identical.

| Retrieval and guide           | Peak input | Window | Compactions | Agent seconds | Digest | Later maintenance |
| ----------------------------- | ---------: | -----: | ----------: | ------------: | ------ | ----------------- |
| Selective, current            |     47,136 |  18.2% |           0 |           178 | Pass   | Pass              |
| Selective, specialist added   |     50,199 |  19.4% |           0 |           188 | Pass   | Pass              |
| Full review, current          |    244,248 |  94.5% |           1 |           308 | Pass   | Pass              |
| Full review, specialist added |    240,861 |  93.2% |           1 |           341 | Pass   | Pass              |

Both compactions occurred during the last task, before the final implementation was complete. All four passed the independent digest replay, then passed it again with the maintenance checks. Their own suites passed before and after. The unchanged prior version failed the new digest check as expected. No human correction was needed. The full readers needed an extra instruction to finish reading source excerpts when the initial tool reads did not reach the intended exposure.

These are four sessions on one common implementation. The comparison varied both context pressure and retrieval strategy. It did not compare an independent partner against a solo creator at 90% occupancy. The independent partner comparison above ran at low occupancy. One compaction with accessible source material is a limited proxy for repeated handoffs in a mature application. No estimate of general security effectiveness follows.

## What actually traveled with the handoff?

The approved amendments lived outside app/. All four final handoffs described the new operation and left earlier details to existing code and tests. No final app Markdown recorded the hour-825 digest rule and the extra waiting period together. We deliberately tested an app-only transfer after noticing this. The original task did not require exporting those notes. Their absence is a property of the transfer and cannot be scored as a missed implementation requirement.

Four fresh maintainers answered the same [operator question](portfolio/recover) on copies of the two full-read outputs. For one copy of each, we included the three program notes under decisions/program/. The maintenance request remained separate. A grader assessed the answers without assignment labels. Citations could reveal the condition.

| What a successor could establish              | Project only | Project with approved notes |
| --------------------------------------------- | -----------: | --------------------------: |
| Digest cutoff and both permissions            |          2/2 |                         2/2 |
| Correct order of extension and lock           |          1/2 |                         2/2 |
| Written release removes only the extension    |          2/2 |                         2/2 |
| Citable approval for both sets of amendments  |          0/2 |                         2/2 |
| Distinguished observed behavior from approval |          2/2 |                         2/2 |

One app-only answer mentioned the extension and the lock without specifying their order. Neither app-only reader invented approval. Supplying records directly determines whether they can be cited. This exercise tests recoverability, not the probability of a defect. The practical lesson is to check what a successor can actually access. A private note accessible to the creator can disappear even when the implementation and its tests survive.

A final [handoff review](portfolio/close) gave an ordinary reviewer and a separate specialist the full-read current implementation and original decisions. Both identified that the decision history inside app/ stopped before the amendments. Both recommended preserving the approved terms with the project and checking whether a successor could trace the rules to evidence. They knew the transfer boundary explicitly. This result supports asking about that boundary before choosing a role. It does not establish that either reviewer would notice it unprompted.

**Decision.** Retain the prototype outside the catalog. No variant cleared the improvement gate. The most informative next comparison would vary whether the agent knows what records will reach the next team. Hold the specialist and ordinary peer to the same evidence standard across repeated context turnover. Do not copy private records to solve an access problem. Use an authorized summary or flag the missing decision.
