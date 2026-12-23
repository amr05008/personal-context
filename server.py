"""FastMCP server for personal context."""

import os
from pathlib import Path

from fastmcp import FastMCP

from personal_context.style import writing_style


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
        expertise.md, projects.md, communication.md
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
        expertise, projects, communication).
        """
        return {f.name: f.read_text() for f in sorted(context_dir.glob("*.md"))}

    @mcp.tool
    def get_writing_style(kind: str | None = None) -> str:
        """Get Aaron's writing style for the kind of thing being written.

        Pass `kind` whenever you know what you are drafting; the guides differ
        a lot between kinds:

        - "work": work chat, group posts, work email, code review, tickets
        - "linkedin": LinkedIn and other social posts
        - "blog": blog posts and other long-form writing

        Free text such as "work chat reply" is matched to the nearest kind.
        With no kind you get the general style and a list of the fuller
        guides available on this machine.
        """
        return writing_style(context_dir, kind)

    return mcp


if __name__ == "__main__":
    server = create_server()
    server.run()
