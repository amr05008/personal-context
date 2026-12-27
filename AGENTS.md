# AGENTS.md

Aaron Roy's personal context: curated markdown about who he is, how he writes and how he likes to work, plus a small amount of code that serves it to agents. The markdown in `context/` is the product. The code exists only to hand it over.

This repo is **public**. Read the public/private rule below before you write anything.

## Where things are

| Path | What it is |
|---|---|
| `context/identity.md` | Background, career, links |
| `context/projects.md` | Current and past projects |
| `context/expertise.md` | What he knows well |
| `context/opinions.md` | Stances on the topics he writes about |
| `context/writing-style.md` | Public voice guide, with annotated examples |
| `context/communication.md` | Strategy and planning documents, speaking publicly about work, collaboration |
| `context/working-with-agents.md` | What agents may do without asking, how code gets merged, where things are written, what done means |
| `server.py` | FastMCP server: `get_writing_style(kind)`, `get_all_context()` |
| `personal_context/cli.py` | The same files from a shell: `personal-context get <name>` |
| `evals/voice_eval.py` | Blind check of whether a guide makes drafts sound like him |
| `docs/travel.example.md` | The shape of the private travel profile, with placeholder values |

To use the context rather than change it: read the files directly, or call the MCP tools or the CLI. Before drafting anything in Aaron's voice, read the style guide for that kind of writing first.

## Public and private

- **This repo holds code and context Aaron has chosen to make public.** Nothing else gets committed.
- **Private context lives in his private vault repo**, not here. On his own machine it appears in `context/` as gitignored files or symlinks: `private.md`, `travel.md`, `work-voice.md`, `linkedin-voice.md`, `editorial-lessons.md`.
- **Those files are often missing**, for example in a cloud session or a fresh clone. If one is missing, say so and carry on without it; if it was a voice guide, say the draft was written without it. Do not recreate it, guess its contents, or put a placeholder in `context/`: the server serves every `context/*.md` as real context. Examples belong in `docs/`.
- **Never commit:** work-internal information, quotes from private sources, anything that identifies his child, financial specifics, account or loyalty numbers. If you are unsure whether something is public, leave it out and ask.
- **`source_refs` filenames are committed** even when the source is not. Give private sources opaque names such as `work-email-1.md`.
- **Only public repos go in `projects.md`.** A private repo stays out of the public context files. Check visibility first (`gh repo view <repo> --json visibility`); if a repo is public, Aaron meant it to be.

## Changing a context file

1. Edit the file and set `last_updated` in its frontmatter. Add new `source_refs`.
2. Re-read the whole file, not just your change, against the rule above. Paraphrase a risky detail rather than deleting the point it supports.
3. Check the other context files for contradictions: they are served together.
4. Stage files by name and check `git status` before you commit.

## Changing code

- Keep it small. The CLI is standard library only. Add a tool, a file or a dependency only when a real use has asked for it.
- Run the tests: `uv sync --extra dev && uv run python -m pytest -v`.
- If you change what the server or the CLI returns, update `README.md` in the same commit.

## Session logs

This repo keeps none, like every repo (see `context/working-with-agents.md`). `.claude/sessions` is gitignored so one is never committed by accident.

- **A decision or lesson that should outlast the session goes in this file or `README.md`.**
- **What changed, why, and what is left goes in the pull request description.**
