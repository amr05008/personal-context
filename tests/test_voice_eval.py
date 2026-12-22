import json

from evals.voice_eval import (
    Case,
    parse_answer,
    parse_arm,
    parse_case,
    parse_ranking,
    run_eval,
)


def test_parse_case_reads_frontmatter_and_body(tmp_path):
    path = tmp_path / "update.md"
    path.write_text("---\nsituation: Monthly update\nregister: composed\n---\n\nHey all,\n\nShipped it.\n")

    case = parse_case(path)

    assert case == Case("update", "Monthly update", "composed", "Hey all,\n\nShipped it.")


def test_parse_case_without_frontmatter(tmp_path):
    path = tmp_path / "plain.md"
    path.write_text("just the text\n")

    assert parse_case(path).text == "just the text"


def test_parse_answer_takes_the_last_one():
    assert parse_answer("ANSWER: A is tempting.\nANSWER: B") == "B"
    assert parse_answer("no verdict") is None


def test_parse_ranking_requires_every_draft_once():
    assert parse_ranking("why\nRANKING: 2, 1, 3", 3) == [2, 1, 3]
    assert parse_ranking("RANKING: 2,2,3", 3) is None
    assert parse_ranking("RANKING: 1,2", 3) is None


def test_parse_arm():
    assert parse_arm("both=a.md, b.md") == ("both", ["a.md", "b.md"])
    assert parse_arm("none=") == ("none", [])


def test_run_eval_scores_arms_blind(tmp_path):
    """A fake model that only sounds right with context should win both measures."""
    context_dir = tmp_path / "context"
    context_dir.mkdir()
    (context_dir / "voice.md").write_text("VOICE-GUIDE")
    cases = [
        Case("one", "a note", "chat", "real text one"),
        Case("two", "a note", "chat", "real text two"),
    ]

    def fake(model, system, user):
        if system.startswith("You turn"):
            return "- a point", 0.01
        if system.startswith("You draft"):
            return ("good draft" if "VOICE-GUIDE" in system else "bad draft"), 0.01
        if "ANSWER" in user:
            # The judge spots a bad draft, and mistakes a good one for the real text.
            a = user.split("<A>\n")[1].split("\n</A>")[0]
            draft_is_a = "draft" in a
            if "bad draft" in user:
                return f"ANSWER: {'B' if draft_is_a else 'A'}", 0.01
            return f"ANSWER: {'A' if draft_is_a else 'B'}", 0.01
        good = user.index("good draft") < user.index("bad draft")
        return f"RANKING: {'1,2' if good else '2,1'}", 0.01

    results = run_eval(
        cases, {"none": [], "voice": ["voice.md"]}, context_dir, tmp_path / "out",
        fake, "d", "j", reps=2, seed=1, workers=2,
    )

    summary = results["summary"]
    assert summary["none"] == {
        "fooled": 0, "spot_trials": 4, "mean_rank": 2.0, "ranked_first": 0, "rank_trials": 4,
    }
    assert summary["voice"] == {
        "fooled": 4, "spot_trials": 4, "mean_rank": 1.0, "ranked_first": 4, "rank_trials": 4,
    }
    assert results["calls"] == 2 + 8 + 8 + 4
    saved = json.loads((tmp_path / "out" / "results.json").read_text())
    assert saved["summary"] == summary
    assert (tmp_path / "out" / "one" / "draft-voice-0.md").read_text() == "good draft\n"
