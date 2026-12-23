---
date: 2026-12-22
summary: get_writing_style now returns the guides for a kind of writing (blog, linkedin, work), with a private work voice and a small blind eval behind it
tags: [writing-style, work-voice, evals, public-private-boundary, code-review]
---

## Summary

Added a private work voice (built elsewhere from a month of real work writing, patterns only) and made `get_writing_style` take a `kind` so a work reply, a LinkedIn post and a blog post each get their own guides. Added `evals/voice_eval.py` to check whether a guide moves drafts toward real sent writing. The repo stays public; everything private is a gitignored file or symlink in `context/`.

## Changes

- `server.py` - `STYLE_GUIDES` table and `get_writing_style(kind)`; the server honors `PERSONAL_CONTEXT_DIR`
- `evals/voice_eval.py`, `tests/test_voice_eval.py` - blind voice eval (brief, draft per arm, spot-the-real, rank)
- `tests/test_server.py` - kinds, schema enum, missing and blank guides
- `context/writing-style.md`, `context/communication.md` - point at the private work voice and the `kind` argument
- `README.md`, `.gitignore` - per-kind guides, the eval, new ignored paths

Commits: `e94fce9` (work voice), `4fce1b2` (eval), PR #2 `6eac1cb..bd5fcd0`, merged as `9086c99`.

## Decisions

- **Public repo, private files.** Not a private repo and not a second MCP: the repo already had the gitignored-file pattern, and it has forks and a blog post pointing at it. A precise description of a work voice is an impersonation guide, so it lives outside the repo and is symlinked in.
- **No kind returns what it returned before** (general style plus the work voice). The first version changed that and the reviewer flagged it as a regression for callers that don't pass a kind yet.
- **Kind is a fixed enum, not free text.** The first version matched keywords; "blog post about <a word containing chat>" resolved to work. The rework deleted the matcher, a separate module, a CLI command and an environment default: one table and nine lines remain.
- **No automated taste judge.** A model judge was checked against 20 outputs the owner had graded blind in another repo: agreement was at chance in every setup tried, including showing it the other 19 verdicts. That script was not kept. The voice eval's ranking is only trustworthy for large, consistent gaps with reasons you can check by eye.

## Notes

- **Eval results (small, directional).** On three held-out long work emails, drafts from the work guide alone ranked ahead of the general style, which ranked no better than no context. Adding a long-form entry to the work guide ranked first in 15 of 15, including the one case it was not written from. The judge still picked the real text every time: that test is too easy as built, because the reference samples share the real text's formula.
- **Example phrases get parroted.** A draft lifted an idiom straight from the guide's example list. Fewer examples may be better.
- **Leakage.** The public style file and the LinkedIn guide were built from the same published posts, so a fair test of those needs a date split: build from posts before a cutoff, test on posts after.
- **Reviewing with another provider's model:** run it in a clean worktree (`git worktree add --detach <dir> <branch>`). Gitignored private context sits in the working directory, and a worktree holds only tracked files. Tests run there with the main checkout's `.venv/bin/python -m pytest`.
- **Stage by name and check `git status` before pushing.** One `git add` with a deleted path failed whole, and the commit that followed held only deletions; the branch was broken on the remote for one commit.
- **Not done:** `projects.md` and the other fact files are still as of 2026-11-07. The 2026-11-07 log mentions one public repo deliberately left out, recorded in local memory; that memory did not survive a machine move, so ask before adding repos to `projects.md`.
- **Not measured:** whether agents actually pass `kind`, and whether the LinkedIn and editorial guides improve drafts.
