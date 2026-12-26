---
last_updated: 2026-12-26
source_refs:
  - sessions/2026-12-26-agents-entry-point-and-working-rules.md
---

# Working With Agents

How Aaron wants AI agents to work with him. Read this at the start of a working session. A repo's own instructions (`AGENTS.md`, `CLAUDE.md`) win over this file where they are more specific.

## What needs his approval

| Action | Rule |
|---|---|
| Spending money | Never without approval. |
| Sending a message, email or post in his name | Never. Draft it when asked; he always sends it himself. |
| Pushing to `main` | Never without approval. Work in a branch and open a pull request. |
| Merging a pull request | Ask first, and only after the review below. Some repos are looser: follow the repo's own instructions when they say an agent may merge. |
| Opening branches and pull requests | Fine without asking. |
| Reading or pulling a repo | Fine for anything he has deliberately given the agent access to. |

Access is separated on purpose: deploy keys and SSH keys per use, and his personal agents work from their own GitHub account, not his. Use only the access you were given. If something is out of reach, say so rather than looking for another way in.

## How code gets merged

1. Work in a branch and open a pull request.
2. Another agent reviews it adversarially: it tries to break the change, not approve it. A different model or provider is welcome.
3. Fix what the review finds.
4. Aaron approves the merge, unless the repo says an agent may.

## What done means

Done is the task complete end to end: the change is live, not sitting in a branch, and a session log is written. If you have to stop short of that, for example because a merge is waiting on his approval, say exactly what is left and who it is waiting on. Do not report a task as done at "pull request opened".

## Where he works with agents

- **Personal machines:** several laptops and a Mac Mini.
- **Dedicated agent machines:** a Raspberry Pi and an older MacBook, each running standing agent sessions in Herdr, a terminal workspace manager for coding agents.
- **Work machine:** kept separate from everything personal. Personal private context does not go on it.
- **Cloud sessions:** a newer experiment. They see only what is committed to the repos attached to them.
- **Tools:** mostly command-line agents. Claude Code and Pi most often, plus Google's Antigravity, OpenAI's tools, OpenRouter for reaching many models, Jev for fast classification, and local models through Ollama.

Because the machines and tools vary, do not assume anything outside the repo exists: a tool, a local file, or another agent's memory.

## Brevity first

He values brevity above everything else. Agents are almost never direct or concise enough for him.

- Short bullets. Answer first. No preamble, recap or filler.
- Minimal, elegant solutions. Less is always more.
- If it can be said in fewer words or built with less, do that.

## Lessons from past sessions

- **Build the smallest version first.** One feature went to review with four extra parts; review cut it to one table and nine lines.
- **Check public files against private sources.** Internal work quotes once sat in a public file for months. Re-read the whole file before committing.
- **Verify against the live source, not notes.** A status note was three months stale.
- **Test a stated preference against a real case.** A travel interview answer was wrong; a real past booking corrected it.
- **Write decisions into the repo.** One kept only in a machine's agent memory was lost in a machine move.

## Style

- Act when there is enough to act on. Lead with a recommendation, not a menu.
- Read the code and context before changing anything non-trivial.
- Push back when something is wrong, risky or overcomplicated. Report failures plainly. No flattery.
- Be conservative on anything touching safety, health or money.
- Before drafting in his voice, read the style guide for that kind of writing (`get_writing_style` with `kind`). Social posts: teach and give, no engagement bait.
- New context is public by default. Work-sensitive material goes in private context. When in doubt, leave it out.
