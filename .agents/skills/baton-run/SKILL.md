---
name: baton-run
description: "Use when running or resuming a Baton issue, selecting the next ready issue, launching an unattended loop or AFK batch, choosing an agent profile, or managing worktrees and cloud checkout."
---

# Baton Runner

## What runs what

- `./.baton/baton run <issue_id>`: run one issue end to end in an isolated
  worktree with coder attempts, configured checks, optional critic, and
  publish.
- `./.baton/baton next`: select one eligible ready issue and run it.
- `./.baton/baton loop`: run ready issues unattended, one fresh run per
  issue, until limit, breaker, time budget, or `.state/STOP`.

Use `--dry-run` on `run` or `next` to print the plan, env, and prompt
without side effects. Inspect progress with `status`, `context`, and
`inspect`; use `metrics` for stored run records.

## Profiles and identity

Agent profiles declare `accept` routing tokens, `agent`, `model`,
optional `command` containing `{prompt}`, `critic`, and optional
`co_author` / `generated_by`. Default profiles are in
`profiles.example.toml`; project files live at
`~/.config/baton/profiles.toml` or `BATON_PROFILES_FILE`.

- `next --profile <name>` and `loop --profile <name>` require an
  executable `command` (unless `next` runs with `--dry-run`).
- Routing-only profiles select work but cannot run an agent headless.
- `--accept` tokens are `cx:low`, `cx:mid`, `cx:high`, `surface:ide`.
- `--allow-downgrade` lets selection fall below the profile floor.

## Isolation and cleanup

- Local runs use `../worktrees/issue-<id>`; cloud sessions claim in place.
- Default attempt count is `2`; timeout is `600` seconds; run checks from
  `check_cmd` in `.baton.toml`.
- Environment isolation comes from `.env.worktree` and `base_port`.
- After two consecutive failures, `loop` opens its circuit breaker.
- `abort <id>` stops one active run; `gc` removes finished worktrees;
  `sync` rebases clean open worktrees onto the base branch.

Read [runner details](references/runner.md) for flags, escalation, and
monitoring.
