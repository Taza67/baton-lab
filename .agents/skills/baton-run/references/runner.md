# Runner details

## Commands

```bash
./.baton/baton run <issue_id> --base main --timeout 600 --max-attempts 2
./.baton/baton next --profile opencode-fast --allow-downgrade
./.baton/baton loop --max 2 --breaker 2 --time-budget 45m
./.baton/baton run <issue_id> --dry-run --json
./.baton/baton inspect --issue <issue_id> --diff --error
```

`run` options: `--base`, `--timeout`, `--max-attempts`, `--dry-run`,
`--critic`, `--auto-land`, `--json`, `--worktrees-dir`.
`next` adds `--profile` and `--allow-downgrade`.
`loop` accepts `--max`, `--breaker`, `--timeout`, `--max-attempts`,
`--time-budget`, `--profile`, `--allow-downgrade`, `--critic`,
`--auto-land`, `--base`, `--worktrees-dir`.

## Lifecycle of one run

1. Select the issue and refuse lock conflicts with active `in-progress` or
   `in-review` issues.
2. Guard the active worktree count (default `2`).
3. Move `ready` to `in-progress`, post a claim comment, create the worktree,
   and write live state and pid markers.
4. Run coder attempts. A run passes when the configured `check_cmd`
   succeeds; a timeout or failed check uses the next attempt.
5. With `--critic` or a profile `critic = true`, run one fresh critic
   cycle after coder checks pass.
6. Publish a passing run: commit, rebase, recheck, push, create or update
   the draft PR, and move the issue to `in-review`.
7. On failure after attempts, push WIP, promote the cx label (or
   `needs-human`), post a blocked comment, save the snapshot, record the run,
   and return `2`.
8. With `--auto-land`, a passing low-risk run calls `land`; high-risk
   runs skip auto-land.

## Loop behavior

- Each loop iteration selects the next eligible ready issue.
- Stop reasons: `empty`, `max`, `breaker`, `time_budget`, or
  `.state/STOP`.
- `loop` holds a systemd sleep inhibitor when available.
- A completed loop returns `3` regardless of stop reason; use the printed
  table and `STOP` rail to read the reason.

## Profiles

```toml
[profiles.opencode-fast]
accept = ["cx:low"]
agent = "opencode"
model = "deepseek-v4.1"
command = ["opencode", "run", "{prompt}"]
```

Optional keys: `harness`, `critic`, `co_author`, `generated_by`.
Profiles without `command` are routing-only and cannot run headless.
`BATON_AGENT`, `BATON_MODEL`, `BATON_HARNESS`, and harness env vars
drive identity detection; Baton removes competing harness markers before
launching an agent.

## Maintenance and diagnostics

- `sync [--base] [--worktrees-dir]`: skip dirty worktrees, abort failed
  rebases, return `1` if any worktree is dirty or diverged.
- `abort <id> [--human]`: terminate active process markers, reset label,
  remove worktree; return `0` if anything changed.
- `gc [--worktrees-dir]`: remove worktrees for merged PRs or closed issues.
- `inspect [run_id] [--issue <id>] [--prompt] [--diff] [--error]`: print
  live state, stored record, or snapshot; explicit misses return `1`.
- `doctor`: diagnose git identity, gh auth, hooks, release pin, and pid
  files; `--json` prints a machine payload.
