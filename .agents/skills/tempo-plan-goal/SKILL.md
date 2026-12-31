---
name: tempo-plan-goal
description: Turn a defined software outcome into a resumable plan with evidence, authority and delivery boundaries. Use when creating, decomposing or revising a goal. Skip vague product discovery, routine one-step work and continuation of an unchanged approved goal.
---

# Plan a useful delivery

Follow project instructions. Locate the request, decisions, relevant work
and available verification procedures. Check current branch and worktree
where applicable. Use the existing issue, plan or equivalent. Without write
authority, return the plan directly. Planning confers no approval to execute.

## Define success

1. State who must finish what, through which interface and under what
   conditions. Check earlier decisions, even in closed goals. Which rules
   still apply? Which exceptions expired? Does the example limit scope or
   illustrate a shared promise? Check a second ordinary case if shared.
2. Define the smallest useful milestone, baseline and exclusions. Give each
   outcome a stable label, observable check and evidence source. Even in a
   short plan, rule out a plausible shortcut. Trace preparation through
   recovery and cleanup. Where would the user still need special setup,
   extra privileges, another person or a different client?
   For optimization, plan to measure the bottleneck and bound potential gains.
   Define a worthwhile gain and when to stop. Mark proposals as tentative.
3. Separate feasibility, functional delivery, qualification and release.
   Keep unmet obligations visible. Say which goals this extends or replaces,
   which evidence still applies and why, and what reopens deferred work.
   Follow stricter project rules. Retire stale pointers when authorized.
   Preserve history and one current action per workstream.

For changes to access, disclosure or retention, include the protection
and its source in acceptance. If available, tempo-application-security
can help settle which outcomes require an owner decision.

## Choose how to learn

Plan clear reversible work directly. When uncertainty could reverse a
decision, detail only the next feedback cycle. Give the decision owner
one example where plausible interpretations predict different results.
Choose the cheapest credible trial, a time limit and a rule to proceed,
revise or stop. Label proposed thresholds and handle unsafe outcomes
separately. Leave inconclusive questions open.

Carry the accepted example and expected result into the delivery checks.
A rejected design can complete an investigation. Discard trial code unless
a production contract, owner and readiness checks justify reuse. Spend
scarce review time on the decision before building competing versions.

## Bound the work

- Record approval source, allowed actions and risk. Distinguish reversible
  local work from high-impact changes such as authorization, money or schema
  changes. Require explicit approval for high risk, expanded scope, destructive
  actions, compatibility breaks, external effects, publication, spend or
  production. Resolve privacy or security uncertainty before affected work.
- For delivery, start with the smallest end-to-end test of the main
  assumption. Identify existing owners and shared behavior before proposing
  new components. Order later work by dependencies. For shared milestones
  name who needs evidence and when. For unpredictable arrivals, limit work
  in progress to review capacity. For each committed unit specify an
  observable exit, focused checks, rollback or compensation and any scarce
  resource. Separate checks needed to develop safely from mandatory integrated
  and release checks. Preserve every required gate.
- Define pause conditions and a finite retry budget. Retry only after a
  changed hypothesis or intervention. Require diagnosis before repeating a
  failed fix and reconciliation before any ambiguous consequential retry.

## Handoff

Summarize scope, approval status, criteria, units, dependencies, current
evidence, unresolved decisions and one immediate action. Use the project's
validator if available. Otherwise check that a fresh reader can select
authorized work and tell success from partial progress. For complex plans
use [goal-quality.md](references/goal-quality.md). Stop at the requested
planning boundary.
