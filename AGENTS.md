# AGENTS

- **Base branch:** `main` (direct commits forbidden)
- **Stack:** `Python 3`
- **Check command:** `python3 -m unittest discover -s tests`
- **Workflow:** Baton

## Baton Rules

- Use `./.baton/baton` for issue, branch, PR, review, and escalation
  lifecycle actions; never mutate Baton-managed state with raw `gh`.
- Read `.agents/skills/baton-workflow/SKILL.md` before issue or PR work.
- Read `.agents/skills/baton-plan/SKILL.md` before writing issues.
- Read `.agents/skills/baton-run/SKILL.md` before running or resuming work.
- Read `.agents/skills/baton-review/SKILL.md` before reviewing or landing.
- Never commit directly to `main`; use a dedicated worktree and PR.
- Keep every diff inside issue locks and never edit tests unless allowed.
