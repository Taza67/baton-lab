# Review details

## FIX comment

````markdown
<!-- baton:v1 kind=fix run_id=<run-id> -->
issue (blocking): expired tokens are still accepted

Location: `src/auth/jwt.py:12`

Suggested fix: reject tokens without a valid `exp` claim.
````

Post it with `./.baton/baton review <pr_id> --problem "..." --location
"path:line" --action "..."`. The marker identifies the Baton FIX comment.
The parser keeps blocking FIX entries until a `kind=fix-resolved` marker
appears.

## Resolved marker

`baton fix` posts one comment after pushing its fix:

````markdown
<!-- baton:v1 kind=fix-resolved run_id=<run-id> -->
## Resolved

Addressed 1 FIX comment on PR #100.
````

## Checks before landing

1. PR title passes `check_title`: `type(scope): lowercase text`,
   55 chars max, no final period.
2. Locks from the issue cover every changed file in the PR; the issue
   must be linked with `Closes #<issue_id>`.
3. The configured `check_cmd` and GitHub PR checks pass.
4. No unresolved FIX comments remain.
5. `land` performs Squash & Merge and updates labels/worktrees.

## Review outcome

- Clean PR: return a merge verdict and let the human or caller run
  `./.baton/baton land <id>`.
- Defects: post one FIX comment per defect, then hand off to
  `./.baton/baton fix <pr_id>` for the next cycle.
- Blocking ambiguity: use `./.baton/baton block <issue_id> --cause ...`
  instead of silently editing outside the contract.
