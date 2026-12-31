# Getting started with Tempo

## 1. Pick one task

If you have a product idea, try `tempo-onboard-project`. If you have an existing codebase and want an independent assessment, try `tempo-assess-codebase`. The [skill guide](README.md#choose-by-task) covers the other choices.

## 2. Install the skill

Check where your agent discovers skills and whether that directory applies to one project or all your projects. Use an existing directory you control. Choose project scope when you want the skills available in only one workspace.

From the Tempo checkout, use Bash 3.2+ and standard Unix utilities to install your chosen folders. Use a path without symlinks and avoid concurrent edits during installation. Replace the example path with the skills directory itself.

```bash
bash scripts/install-portable.sh --target "/path/to/skills" \
  --skill tempo-onboard-project --skill tempo-assess-codebase
```

For all ten, omit the selection.

```bash
bash scripts/install-portable.sh --target "/path/to/skills"
```

For a manual installation, copy the entire chosen directory from [the skill collection](.agents/skills/) into an unused destination. Confirm that the resulting path looks like `/path/to/skills/tempo-onboard-project/SKILL.md`, with its `references/` directory alongside the file. Avoid copying over a local customization. See [migration and recovery](MIGRATION.md) if an existing folder differs.

## 3. Try it in your own workspace

Refresh your agent's skill discovery or start a new session. Check that your agent lists the selected skill. If it does not, check the discovery directory, nesting and agent support for `SKILL.md` folders.

For a new idea, ask the following.

> Use tempo-onboard-project. I'd like neighbors to lend each other tools. Help me identify the first useful workflow, the biggest unknown and a quick way to tell if it works. Ask only about decisions that affect that first version. Wait for my approval before implementation.

For an existing project, try this instead.

> Use tempo-assess-codebase in read-only mode. Trace how a refund is calculated and authorized. Show the relevant files, distinguish confirmed behavior from assumptions, and rank the two most important improvements. Do not call external services.

Look for concrete observations and unresolved decisions. Clarify mistakes before approving work. The agent can use existing issues, project notes or your conversation for short tasks. For multi-session work, agree where to keep a concise handoff and which evidence must stay private.

For a decision about access, try this with the specialist installed.

> Use tempo-application-security. Our club wants to send queued announcements. Who should be allowed to send them, what if their role changes before delivery, and which decisions do I need to make? Advice only.

[More examples](PROMPTING.md) show how to plan, implement and review a change with a subset of the skills.

## Maintaining this collection

Only contributors changing Tempo itself need [the development setup](BOOTSTRAP.md) with `./bootstrap` and the contributor gate `pnpm verify`.
