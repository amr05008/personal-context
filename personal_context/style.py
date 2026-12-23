"""Pick the writing-style guides that match what is being written.

Standard library only, so both the MCP server and the CLI can use it.
"""

from __future__ import annotations

import os
from pathlib import Path

BASE = "writing-style.md"
ENV_DEFAULT_KIND = "PERSONAL_CONTEXT_DEFAULT_KIND"

# Kind of writing -> guides to return, in order. Every file but the base is
# optional and private (gitignored); one that isn't there is skipped.
KINDS: dict[str, tuple[str, ...]] = {
    "blog": (BASE, "editorial-lessons.md"),
    "linkedin": (BASE, "linkedin-voice.md", "editorial-lessons.md"),
    "work": ("work-voice.md",),
}
# Words an agent might use for a kind, checked in order against the request.
ALIASES: tuple[tuple[str, str], ...] = (
    ("linkedin", "linkedin"),
    ("social", "linkedin"),
    ("work", "work"),
    ("slack", "work"),
    ("chat", "work"),
    ("review", "work"),
    ("ticket", "work"),
    ("blog", "blog"),
    ("post", "blog"),
    ("essay", "blog"),
    ("newsletter", "blog"),
)


def resolve_kind(kind: str | None) -> str | None:
    """Map a free-text request ("work chat reply", "LinkedIn post") to a kind."""
    text = (kind or os.environ.get(ENV_DEFAULT_KIND) or "").strip().lower()
    if not text:
        return None
    if text in KINDS:
        return text
    for word, target in ALIASES:
        if word in text:
            return target
    return None


def style_files(context_dir: Path, kind: str | None) -> list[str]:
    """The guide files to return for a kind, limited to those that exist."""
    resolved = resolve_kind(kind)
    wanted = KINDS[resolved] if resolved else (BASE,)
    found = [name for name in wanted if (context_dir / name).is_file()]
    # A kind whose own guide is missing still gets the general style.
    if not found and (context_dir / BASE).is_file():
        found = [BASE]
    return found


def available_kinds(context_dir: Path) -> list[str]:
    """Kinds that have at least one guide beyond the general style."""
    return [
        kind
        for kind, files in KINDS.items()
        if any(name != BASE and (context_dir / name).is_file() for name in files)
    ]


def writing_style(context_dir: Path, kind: str | None = None) -> str:
    files = style_files(context_dir, kind)
    if not files:
        return "writing-style.md not found. Run the ingest script first."
    text = "\n\n---\n\n".join((context_dir / name).read_text().rstrip() for name in files)
    kinds = available_kinds(context_dir)
    if resolve_kind(kind) is None and kinds:
        text += (
            "\n\n---\n\nThis is the general style. There are fuller guides for: "
            + ", ".join(kinds)
            + ". Ask again with `kind` set to the one that matches what you are writing."
        )
    return text + "\n"
