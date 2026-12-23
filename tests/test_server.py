import asyncio

import pytest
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


def _guides(tmp_path):
    (tmp_path / "writing-style.md").write_text("GENERAL")
    (tmp_path / "work-voice.md").write_text("WORK")
    (tmp_path / "linkedin-voice.md").write_text("LINKEDIN")
    (tmp_path / "editorial-lessons.md").write_text("LESSONS")


def test_get_writing_style_by_kind(tmp_path):
    _guides(tmp_path)

    assert _style(tmp_path) == "GENERAL\n\n---\n\nWORK"
    assert _style(tmp_path, kind="work") == "WORK"
    assert _style(tmp_path, kind="blog") == "GENERAL\n\n---\n\nLESSONS"
    assert _style(tmp_path, kind="linkedin") == "GENERAL\n\n---\n\nLINKEDIN\n\n---\n\nLESSONS"


def test_get_writing_style_rejects_unknown_kind(tmp_path):
    _guides(tmp_path)

    tools = asyncio.run(create_server(tmp_path).list_tools())
    schema = next(t for t in tools if t.name == "get_writing_style").parameters
    assert {"enum": ["blog", "linkedin", "work"], "type": "string"} in schema["properties"]["kind"]["anyOf"]
    with pytest.raises(Exception, match="kind"):
        _style(tmp_path, kind="blog post about Manychat")


def test_get_writing_style_skips_missing_and_empty_guides(tmp_path):
    (tmp_path / "writing-style.md").write_text("GENERAL")
    (tmp_path / "editorial-lessons.md").write_text("  \n")

    assert _style(tmp_path) == "GENERAL"
    assert _style(tmp_path, kind="blog") == "GENERAL"
    assert _style(tmp_path, kind="linkedin") == "GENERAL"
    assert _style(tmp_path, kind="work").startswith("work-voice.md not found. Call again without kind")


def test_get_writing_style_needs_the_base_guide(tmp_path):
    (tmp_path / "editorial-lessons.md").write_text("LESSONS")
    (tmp_path / "work-voice.md").write_text(" \n")

    assert _style(tmp_path, kind="blog").startswith("writing-style.md not found.")
    assert _style(tmp_path, kind="work").startswith("work-voice.md not found.")
    (tmp_path / "writing-style.md").write_text("")
    assert _style(tmp_path, kind="linkedin").startswith("writing-style.md not found.")
    assert _style(tmp_path) == "writing-style.md not found."


def test_context_dir_from_environment(tmp_path, monkeypatch):
    """PERSONAL_CONTEXT_DIR sets the default context directory."""
    (tmp_path / "writing-style.md").write_text("# Writing Style\nFrom env dir.")
    monkeypatch.setenv("PERSONAL_CONTEXT_DIR", str(tmp_path))

    mcp = create_server()

    text = asyncio.run(mcp.call_tool("get_writing_style", {})).content[0].text
    assert "From env dir" in text
