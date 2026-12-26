"""FastMCP server for personal context."""

import os
from pathlib import Path
from typing import Literal

from fastmcp import FastMCP

# Which guides each kind of writing gets. The first must exist; the rest are
# optional private files, skipped when absent or empty.
STYLE_GUIDES = {
    None: ("writing-style.md", "work-voice.md"),
    "blog": ("writing-style.md", "editorial-lessons.md"),
    "linkedin": ("writing-style.md", "linkedin-voice.md", "editorial-lessons.md"),
    "work": ("work-voice.md",),
}


def create_server(context_dir: Path | None = None) -> FastMCP:
    """Create and configure the FastMCP server.

    Args:
        context_dir: Path to context files. Defaults to the
            PERSONAL_CONTEXT_DIR environment variable, then ./context/
    """
    if context_dir is None:
        configured = os.environ.get("PERSONAL_CONTEXT_DIR")
        if configured:
            context_dir = Path(configured).expanduser()
        else:
            context_dir = Path(__file__).parent / "context"

    mcp = FastMCP("personal-context")

    @mcp.resource("context://{filename}")
    def get_context(filename: str) -> str:
        """Read a specific personal context file by name.

        Available files: identity.md, writing-style.md, opinions.md,
        expertise.md, projects.md, communication.md, working-with-agents.md
        """
        path = (context_dir / filename).resolve()
        if not path.is_relative_to(context_dir.resolve()):
            return "Access denied: path outside context directory"
        if not path.exists():
            available = [f.name for f in context_dir.glob("*.md")]
            return f"File '{filename}' not found. Available: {', '.join(available)}"
        return path.read_text()

    @mcp.tool
    def get_all_context() -> dict[str, str]:
        """Get all personal context files at once.

        Returns a dictionary mapping filename to file contents for all
        context markdown files (identity, writing-style, opinions,
        expertise, projects, communication, working-with-agents).
        """
        return {f.name: f.read_text() for f in sorted(context_dir.glob("*.md"))}

    @mcp.tool
    def get_writing_style(kind: Literal["blog", "linkedin", "work"] | None = None) -> str:
        """Get Aaron's writing style. Pass the kind of writing when it is one of these:

        - "work": work chat, group posts, work email, code review, tickets
        - "linkedin": LinkedIn and other social posts
        - "blog": blog posts and other long-form writing

        With no kind you get the general style, plus the work voice if present.
        """
        names = STYLE_GUIDES[kind]
        guides = [
            path.read_text().strip() if path.is_file() else ""
            for path in (context_dir / name for name in names)
        ]
        if not guides[0]:
            hint = " Call again without kind for the general style." if kind else ""
            return f"{names[0]} not found.{hint}"
        return "\n\n---\n\n".join(text for text in guides if text)

    return mcp


if __name__ == "__main__":
    server = create_server()
    server.run()
