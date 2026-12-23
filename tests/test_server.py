import asyncio
from pathlib import Path

from server import create_server


def test_list_tools(tmp_path):
    """Test that the server registers expected tools."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()
    (context_dir / "identity.md").write_text("# Identity\nTest identity content")
    (context_dir / "writing-style.md").write_text("# Writing Style\nTest style content")

    mcp = create_server(context_dir)

    tools = asyncio.run(mcp.list_tools())
    tool_names = [t.name for t in tools]
    assert "get_all_context" in tool_names
    assert "get_writing_style" in tool_names


def test_get_all_context(tmp_path):
    """Test that get_all_context returns all markdown files."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()
    (context_dir / "identity.md").write_text("# Identity\nTest identity content")
    (context_dir / "writing-style.md").write_text("# Writing Style\nTest style content")

    mcp = create_server(context_dir)

    result = asyncio.run(mcp.call_tool("get_all_context", {}))
    # result.structured_content contains the dict directly
    data = result.structured_content
    assert "identity.md" in data
    assert "writing-style.md" in data
    assert "Test identity content" in data["identity.md"]


def test_get_writing_style(tmp_path):
    """Test the writing style convenience tool."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()
    (context_dir / "writing-style.md").write_text("# Writing Style\nI write casually.")

    mcp = create_server(context_dir)

    result = asyncio.run(mcp.call_tool("get_writing_style", {}))
    text = result.content[0].text
    assert "I write casually" in text


def test_path_traversal_guard(tmp_path):
    """Test that path traversal is caught by the resolve + is_relative_to guard."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()

    # Simulate what the handler does: resolve and check containment
    traversal_inputs = ["../../etc/passwd", "../server.py", "foo/../../etc/passwd"]
    for filename in traversal_inputs:
        path = (context_dir / filename).resolve()
        assert not path.is_relative_to(context_dir.resolve()), (
            f"Path traversal not caught for: {filename}"
        )

    # Valid filename should pass
    valid = (context_dir / "identity.md").resolve()
    assert valid.is_relative_to(context_dir.resolve())


def test_get_writing_style_missing(tmp_path):
    """Test writing style tool when file doesn't exist."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()

    mcp = create_server(context_dir)

    result = asyncio.run(mcp.call_tool("get_writing_style", {}))
    text = result.content[0].text
    assert "not found" in text


def _style(context_dir, **arguments):
    mcp = create_server(context_dir)
    return asyncio.run(mcp.call_tool("get_writing_style", arguments)).content[0].text


def test_get_writing_style_by_kind(tmp_path):
    """Each kind returns its own guides; private ones only when present."""
    (tmp_path / "writing-style.md").write_text("GENERAL")
    (tmp_path / "work-voice.md").write_text("WORK")
    (tmp_path / "linkedin-voice.md").write_text("LINKEDIN")
    (tmp_path / "editorial-lessons.md").write_text("LESSONS")

    work = _style(tmp_path, kind="work chat reply")
    assert "WORK" in work and "GENERAL" not in work and "LESSONS" not in work

    linkedin = _style(tmp_path, kind="LinkedIn post")
    assert linkedin.index("GENERAL") < linkedin.index("LINKEDIN") < linkedin.index("LESSONS")
    assert "WORK" not in linkedin

    blog = _style(tmp_path, kind="blog")
    assert "GENERAL" in blog and "LESSONS" in blog and "LINKEDIN" not in blog

    general = _style(tmp_path)
    assert "GENERAL" in general and "WORK" not in general
    assert "fuller guides for: blog, linkedin, work" in general


def test_get_writing_style_kind_without_its_guide_falls_back(tmp_path):
    (tmp_path / "writing-style.md").write_text("GENERAL")

    assert _style(tmp_path, kind="work").strip() == "GENERAL"
    assert _style(tmp_path, kind="something else").strip() == "GENERAL"


def test_default_kind_from_environment(tmp_path, monkeypatch):
    (tmp_path / "writing-style.md").write_text("GENERAL")
    (tmp_path / "work-voice.md").write_text("WORK")
    monkeypatch.setenv("PERSONAL_CONTEXT_DEFAULT_KIND", "work")

    assert _style(tmp_path).strip() == "WORK"
    assert "GENERAL" in _style(tmp_path, kind="blog")


def test_context_dir_from_environment(tmp_path, monkeypatch):
    """PERSONAL_CONTEXT_DIR sets the default context directory."""
    (tmp_path / "writing-style.md").write_text("# Writing Style\nFrom env dir.")
    monkeypatch.setenv("PERSONAL_CONTEXT_DIR", str(tmp_path))

    mcp = create_server()

    text = asyncio.run(mcp.call_tool("get_writing_style", {})).content[0].text
    assert "From env dir" in text
