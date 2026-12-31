# Tempo

Tempo gives coding agents ten independent software engineering skills. Use one to answer a question about your codebase, or combine them to take a feature from an idea to a verified change. Each skill works with your project's language, framework, tools and conventions.

For example, ask your agent to use **tempo-design-architecture** before it builds a second way to approve requests.

> We approve requests in the dashboard. We're adding an API. Trace where permissions and state changes live today. Show me how both clients can use the same rules and which differences should remain. Keep this review read-only.

A useful answer identifies the actual decision points in your code, compares options, and explains how to demonstrate that a denied request leaves state unchanged.

## Install a skill

From a trusted Tempo checkout, replace the path below with your agent's **existing skills directory**. This is where your agent looks for skill folders. Keep it separate from your application root.

```bash
bash scripts/install-portable.sh --target "/path/to/skills" --skill tempo-design-architecture
```

Repeat `--skill` for a selection or omit it to install all ten. You can also copy one complete skill folder from [the collection](.agents/skills/) into an unused location in your skills directory. The skills require no Tempo project files, language runtime or sibling skills.

See [Getting started](GETTING_STARTED.md) for a first session and [Migration](MIGRATION.md) for existing installations.

## Choose by task

| You want to…                                                                      | Start with                                                                       |
| --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| Turn a rough idea into a useful first outcome or understand an unfamiliar project | [tempo-onboard-project](.agents/skills/tempo-onboard-project/SKILL.md)           |
| Break an approved outcome into small, testable steps                              | [tempo-plan-goal](.agents/skills/tempo-plan-goal/SKILL.md)                       |
| Compare designs and find existing behavior to reuse                               | [tempo-design-architecture](.agents/skills/tempo-design-architecture/SKILL.md)   |
| Define application protections and verify them through a change or handoff        | [tempo-application-security](.agents/skills/tempo-application-security/SKILL.md) |
| Decide what to check now and what needs a full qualification run                  | [tempo-design-verification](.agents/skills/tempo-design-verification/SKILL.md)   |
| Resume approved work and keep progress useful across sessions                     | [tempo-execute-goal](.agents/skills/tempo-execute-goal/SKILL.md)                 |
| Challenge a change and the evidence for accepting it                              | [tempo-review-change](.agents/skills/tempo-review-change/SKILL.md)               |
| Find structural problems in existing software without changing it                 | [tempo-assess-codebase](.agents/skills/tempo-assess-codebase/SKILL.md)           |
| Simplify an implementation while preserving behavior and measuring the result     | [tempo-refactor-system](.agents/skills/tempo-refactor-system/SKILL.md)           |
| Diagnose a failed fix before trying another correction                            | [tempo-perform-rca](.agents/skills/tempo-perform-rca/SKILL.md)                   |

## How Tempo works

Start with the smallest outcome someone can use. Look for responsibilities the software already handles. Challenge the design with a second real consumer and the tests with an incorrect result. Keep enough evidence for someone else to resume safely. If the work keeps producing more plans and checks, ask what changed for the user and which decision the next check will inform.

To carry a preference across sessions, ask during onboarding, “Leverage Tempo skills throughout this project. Record that preference in the existing maintainer guide for future sessions.”

When records serve different purposes, give them different values in a test. For example, if a bulletin permits display and a published card supplies the title, check that the display uses the card's title and stays empty when either record is missing.

When access or data handling changes, establish the rule before building and check the result afterward. Use **tempo-application-security** for focused help. For consequential changes, an authorized independent reviewer can form expectations before hearing the author's rationale. The same work can proceed with one agent under your project's review rules.

Your instructions and the project's requirements govern the work. Installing a skill grants no permission to modify a project, spend money, publish, deploy or access private data. [Prompt examples](PROMPTING.md) show how to set boundaries and combine skills.

## Contributing to Tempo

In **this repository**, follow [AGENTS.md](AGENTS.md), use `./bootstrap` for contributor setup and run `pnpm verify` for [verification](VERIFY.md). These tools maintain the collection and stay out of skill installations.

## Choosing the next engineering step

If a team asks for an app because people misread a label, try **tempo-onboard-project** to find out where the confusion starts. Use **tempo-plan-goal** to decide what a short rehearsal can establish and when to abandon the idea. A clear, reversible wording fix can go straight to implementation when authorized.

For code that looks alike, ask **tempo-refactor-system** which callers must change together if one policy moves. To judge the result, count what the next maintainer must understand, change and verify. Moving complexity into callers can make a smaller implementation more expensive to use.
