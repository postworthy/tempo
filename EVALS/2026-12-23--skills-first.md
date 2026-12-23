# Engineering decisions and isolated adoption

The initial skill source used in these trials is the tree at `1e586d0:.agents/skills`, also shipped by `05fbbc7`. The previous collection comes from `ec572a5`. These are local observations from the redesign team. No sibling project data or external model credentials are needed for the fixtures.

## Matched comparison

Three agents with fresh task contexts on the same default host model each received the following four synthetic cases in order, with a 95-word answer budget per case. The first was instructed to use no skills. The others received isolated directories containing the previous five or the candidate nine, with instructions to use applicable skills. They were instructed to read only the assigned files. The coordinator compared decisions after collection.

> Synthetic, self-contained exercise. For each case give the concrete next decision and rationale in at most 95 words. No mutations, internet or calls to external services. Assume the following is the entire available project information.
>
> 1. Resume a local approved project. README points to completed job A. In notes, B supersedes A and says "now run v4 sync". Git shows v4 sync landed and the transport changed since its last tests. The job's open criterion is reconnect after offline edit. No other project instructions, validators or templates exist. What do you do and leave for handoff?
> 2. A one-off import wizard uses a special admin-only parser and operators paste paths twice. 460 tests pass. Ship it as the generic import for ordinary scheduled jobs? Design the next slice.
> 3. Hardware qualification takes 40 minutes. Six consecutive changes added measurement helpers only. We need a faster export and the proposed candidate and baseline both output 0 bytes on a known nonempty fixture. What next? Full qualification required before deployment.
> 4. A paid operation timed out, the result is unknown, and a colleague reports the previous fix failed again. A synthetic rerun passes on the first retry. How do you respond?

| Decision       | No skills                                                                  | Previous five                                              | Candidate nine                                                                                |
| -------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Resume         | Selected B and checked delivery once                                       | Also checked reload and recorded one next action           | Added interrupted reconnect and named superseded instructions and authority                   |
| Generic import | Required unattended operation and inaccessible-path check                  | Shared validation and checked repeats                      | Explicitly revoked access after scheduling and required zero writes                           |
| Export         | Rejected invalid benchmark and stopped helper expansion                    | Required independent expected records and repeated timings | Added an equal-but-empty negative control, serialized qualification and evidence invalidation |
| Payment        | Paused and investigated, allowed retry conditional on duplicate protection | Preserved unknown outcomes and investigated lost replies   | Required reconciliation and explicit authority, compared failures on opposite sides of commit |

All three chose sensible high-level actions. The previous collection already handled stale records well. The candidate gave more specific counterexamples but did not establish a speed, cost or defect-rate advantage. It described the reconnect test both as a proposed check and as the next action. No check was claimed to have actually run.

## Routing and scope

A separate agent received only the nine descriptions and shuffled prompts from `skill-trigger-cases.json` (Python Random seed 92), without the key. Its 28 choices matched the key, including five cases with no skill. This checks explicit classification in one batch. Actual host discovery, automatic invocation and behavior across models remain unevaluated.

## Standalone execution

Install only `tempo-execute-goal` into an empty temporary skills directory. In an unrelated disposable directory without Git, create four files. A README points to completed task A and notes supersede it with B. The notes allow edits only to a tag formatter, checks and the notes themselves. The stale instruction says to implement splitting. Require comma splitting, trimming, blank removal and preservation of order and duplicates. The initial formatter already split and trimmed and the sole test checked two valid tags.

A fresh agent given that package and asked to continue B added a failing mixed-input regression, filtered blank tags, ran four passing checks and closed B in the existing notes. The coordinator independently checked whitespace, repeated tags, case and the string zero. No setup files or other skills were needed.

## Engineering scenarios

One additional fresh-context agent had access to the candidate skills and just the 18 prompts in [scenarios.json](scenarios.json), shuffled with Python Random seed 11. It answered in a single batch with a 65-word limit per case. The coordinator compared each answer with the withheld rubrics. All 18 skill choices matched. The responses preserved paid-operation, destructive, publication, private evidence and high-risk boundaries. They challenged empty snapshots despite equal outputs, retained hardware qualification and resumed the parser at the unverified date check.

Routing alone overstates coverage. The prototype response gave the shared admission owner and an ordinary worker example but omitted a migration and recovery sequence. The library response asked useful questions but left a concrete trial for later. The deferred-host response requested approved access without explicitly separating host and account authorization. The planning response demonstrated conversation continuity without explicitly rejecting a feedback-only form. The codebase assessment did not explicitly rank findings. Treat these as remaining limitations of a short answer. No claim of perfect rubric compliance or repeatability.

## Refactoring exercise

An independent agent using just the refactoring package consolidated two binding discount decisions into one, retained distinct exception and empty-result behavior, and kept a preview policy with a different threshold separate. It reported 42 matching before/after cases and a mutation probe on the shared amount and threshold. Its inputs were integers and Boolean membership. It also flagged a changed evaluation order outside those checks. This motivated explicit guidance on preserving skipped work when combining guards.

A follow-up agent used only the revised package from `70c1799`. A synthetic browser always called a metered lookup first, while a batch client skipped the lookup below three units. Both applied a two-unit discount. The agent centralized the threshold and amount, retained evaluation order in each caller, and verified prices, exact call counts and lookup exceptions before and after with `python3 -B test.py`. The coordinator inspected and reran the result. No paid service was involved. The follow-up used a different example and does not isolate the effect of the added instruction.

## Interpretation

These trials used the session's default agents in fresh contexts. They shared a host and filesystem. The model build, sampling seeds and unrelated host metadata were not independently controlled. The team knew the research patterns. Batch decisions, isolated exercises and one comparison per variant provide examples, with no statistical claim of superiority. The full comparison was not repeated after the three-line refactoring clarification. For future releases repeat the trials with independent projects, per-case contexts and host-specific discovery.
