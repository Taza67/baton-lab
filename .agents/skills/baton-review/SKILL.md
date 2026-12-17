---
name: baton-review
description: "Use when reviewing or gating a Baton pull request, posting FIX comments, resolving review feedback with baton fix, verifying locks and checks, or deciding whether a PR can land."
---

# Baton Review

## Gate rules

- Check the PR title matches `type(scope): lowercase subject`: one of
  `feat`, `fix`, `refac`, `test`, `chore`, `spec`, at most 55
  chars, no final period.
- Check every changed file stays inside the linked issue locks and matches
  the issue contract and acceptance checks.
- Check the configured `check_cmd` (from `.baton.toml`) and PR checks.
- Any open FIX comment blocks landing.
- Label `allow-infra` is required before infrastructure paths or lockfiles
  may change; never bypass the infra guard.
- Low-risk review checks CI, locks, and PR summary compliance; high-risk
  review reads the full diff for security, error handling, edge cases, and
  acceptance coverage.

## FIX comments

Post one FIX review comment per concrete defect using
`./.baton/baton review <pr_id> --problem "..." --location "path:line"
--action "..."`. Baton generates the Conventional Comment envelope
(`issue (blocking): <problem>`), `Location:`, `Suggested fix:`, marker,
and footer. Never post free-form review comments or raw `gh` comments.

Resolve review feedback with `./.baton/baton fix <pr_id>`: it reads
unresolved FIX markers, runs the fix prompt with the configured agent,
checks, commits, pushes, and posts a `Resolved` comment. With no open FIX,
it returns `0` without side effects.

## Landing

`./.baton/baton land <pr_id or issue_id>` refuses open FIX comments and
non-passing PR checks, then squash-merges, moves the issue from
`in-review` to `done`, removes its worktree and branch, and pulls the
base branch unless `--no-pull`.

Read [review details](references/review.md) for comment fields,
checks, and verdict routing.
