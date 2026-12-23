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

1. Describe who does what and the visible result. Identify the smallest
   useful milestone, baseline and non-goals. Separate feasibility, functional
   delivery, operational qualification and release. Keep outstanding obligations
   visible when only one milestone is authorized.
2. Give each outcome a stable label, observable check and evidence source.
   Imagine the least useful implementation that could pass them all. Add
   a discriminating case if that implementation would disappoint the user.
   For optimization, specify meaningful improvement and a reassessment point.
3. Reconcile existing goals. Name what this plan extends, supersedes or defers,
   which evidence carries over and why, and what reopens deferred work. Keep
   one current next action for this workstream. Retire conflicting pointers
   when authorized. Preserve history and respect stricter project rules.

## Bound the work

- Record approval source, allowed actions and risk. Distinguish reversible
  local work from high-impact changes such as authorization, money or schema
  changes. Require explicit approval for high risk, expanded scope, destructive
  actions, compatibility breaks, external effects, publication, spend or
  production. Resolve privacy or security uncertainty before affected work.
- Start with the smallest end-to-end demonstration that tests the main
  assumption. Identify existing owners and shared behavior before proposing
  new components. Order the rest by dependencies. For each unit specify an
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
