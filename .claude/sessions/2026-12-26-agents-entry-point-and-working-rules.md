---
date: 2026-12-26
summary: Added AGENTS.md as the agent entry point and a seventh context file, working-with-agents.md, built from an interview
tags: [agents-md, working-with-agents, approvals, public-private-boundary]
---

## Summary

Reviewed the repo as an "operating manual for agents" heading into 2027. It was current as a voice system but had no agent entry point and only seven generic bullets on how to work with Aaron. Added `AGENTS.md` and a dedicated `context/working-with-agents.md` from a short voice interview. Done in a cloud session, which sees none of the gitignored private files.

## Changes

- `AGENTS.md`, `CLAUDE.md` - entry point: file map, public/private rule, update steps; `CLAUDE.md` imports it
- `context/working-with-agents.md` - approvals table, definition of done, brevity, lessons
- `context/communication.md` - agent section replaced with a pointer
- `personal_context/cli.py`, `server.py`, `README.md` - seventh public document registered and documented; `get --all` now skips absent public documents
- `tests/test_cli.py` - test for that

## Decisions

- **Repo stays public.** It holds code and already-published material; richer context goes in the private vault and is symlinked in locally.
- **A separate file, not a section of `communication.md`.** One small file an agent can be pointed at from any machine. No new MCP tool: `get_all_context` and the CLI already serve it.
- **Merging is "ask first" by default**, with a repo allowed to say otherwise, because the rule varies by repo.
- **Agent GitHub account described, not named**, since this repo is public.
- **No machine, tool or access inventory.** Useful to an attacker, little use to an agent; the file says only to assume nothing outside the repo exists.

## Notes

- **Not done:** refreshing the public work paragraph; `projects.md` and the other fact files are still as of 2026-11-07.
- **Review:** an adversarial review of the first draft cut the machine and access inventory from the new file, closed a hole where a pull request could grant itself permission to merge, and fixed `get --all` failing when a public document is absent.
- **Cloud sessions:** to give one private context, attach the vault repo to it; do not move private files here.
- `gh pr create` fails in cloud sessions (no GraphQL); use `gh api repos/<owner>/<repo>/pulls`.
