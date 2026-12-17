---
name: baton-plan
description: "Use when creating, editing, splitting, or reviewing Baton issues and epics: writing the structured issue contract, locks, title, risk/cx/surface labels, acceptance checks, and Blocked by links. Use before opening or changing an issue in a Baton-managed repository."
---

# Baton Issue Planning

## Scope

Create issues that pass `./.baton/baton issue lint` and can be claimed by
one isolated agent worktree.

## Issue contract

1. Choose a lowercase scope and a commit type from
   `feat`, `fix`, `refac`, `test`, `chore`, `spec`.
2. Write a clear outcome title: no scope prefix, at most 72 characters,
   no final period.
3. Fill the structured issue form sections: `Scope`, `Type`,
   `Base branch`, `Locks`, `Contract`, and `Acceptance`.
4. Declare one to five lock globs, one bullet per line, each glob
   wrapped in backticks.
5. Use `### Blocked by` only for integer issue ids that must merge first.
6. Run `./.baton/baton issue lint <file>` before opening the issue. Pass
   `--title` and repeatable `--label` to lint those fields too.
7. Create it with `./.baton/baton issue create <file> --title "..."`
   and repeatable `--label risk:*`/`--label cx:*`; `ready` is added
   automatically. The GitHub form remains available for human intake.

Read [issue contract rules](references/issue-contract.md) for the exact
sections, labels, and lint behavior.

## Slicing and dependencies

- Keep locks disjoint across parallel ready issues; overlapping locks
  explain `graph` conflicts.
- Use `./.baton/baton graph` to check waves, cycles, and conflicts.
- Keep central wiring in a later issue blocked by the parallel issues.
- Use the issue `Base branch` field when an issue must target a
  non-default branch; `claim`, `submit`, `run`, `handoff`, and
  `block` honor it.

## Required labels

Every active issue needs exactly one `risk:*` label and one `cx:*`
label; risk, cx, and surface come from labels, not body text. Use
`surface:ide` when the work needs an interactive IDE surface, and
`allow-infra` only when infrastructure edits are intentional.
