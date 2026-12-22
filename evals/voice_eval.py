"""Blind voice eval: do the context files make drafts sound like the author?

For each real, already-sent piece of writing (a "case"):

1. brief  - a model reduces the real text to a neutral list of facts and asks.
2. draft  - a model writes the message from that brief once per arm, where an
            arm is a set of context files (none, style, work, style+work, ...).
3. spot   - a judge sees the real text and one draft, unlabelled and shuffled,
            next to other real samples by the author, and picks the real one.
            A draft "fools" the judge when the judge picks the draft.
4. rank   - a judge sees the real text and one draft per arm, shuffled, and
            ranks the drafts by closeness to the author's voice.

Standard library only. Models are called through `claude -p` with tools, MCP
servers, settings and skills switched off, so nothing personal leaks into a
run except the context files an arm names.

Cases and run output hold real writing: both directories are gitignored.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Sequence

REPO = Path(__file__).resolve().parent.parent
DEFAULT_CASES = REPO / "evals" / "cases"
DEFAULT_OUT = REPO / "evals" / "out"
DEFAULT_ARMS = {
    "none": [],
    "style": ["writing-style.md"],
    "work": ["work-voice.md"],
    "style+work": ["writing-style.md", "work-voice.md"],
}
MAX_REFERENCES = 3
REFERENCE_CHARS = 1800

# (model, system prompt, user prompt) -> (reply text, cost in USD)
Caller = Callable[[str, str, str], tuple[str, float]]


@dataclass(frozen=True)
class Case:
    name: str
    situation: str
    register: str
    text: str


def parse_case(path: Path) -> Case:
    """Read a case file: optional `key: value` frontmatter, then the real text."""
    raw = path.read_text()
    meta: dict[str, str] = {}
    body = raw
    if raw.startswith("---\n"):
        head, sep, rest = raw[4:].partition("\n---\n")
        if sep:
            body = rest
            for line in head.splitlines():
                key, colon, value = line.partition(":")
                if colon:
                    meta[key.strip()] = value.strip()
    text = body.strip()
    if not text:
        raise ValueError(f"case has no text: {path}")
    return Case(
        name=path.stem,
        situation=meta.get("situation", "A message the author sent."),
        register=meta.get("register", "unspecified"),
        text=text,
    )


def load_cases(cases_dir: Path) -> list[Case]:
    return [parse_case(path) for path in sorted(cases_dir.glob("*.md"))]


def parse_arm(spec: str) -> tuple[str, list[str]]:
    """Parse `name=file1.md,file2.md`; `name=` is an arm with no context."""
    name, equals, files = spec.partition("=")
    if not equals or not name.strip():
        raise argparse.ArgumentTypeError(f"arm must look like name=file.md,...: {spec!r}")
    return name.strip(), [f.strip() for f in files.split(",") if f.strip()]


def parse_answer(reply: str) -> str | None:
    found = re.findall(r"ANSWER:\s*\**\s*([AB])\b", reply)
    return found[-1] if found else None


def parse_ranking(reply: str, count: int) -> list[int] | None:
    found = re.findall(r"RANKING:\s*\**\s*([\d,\s]+)", reply)
    if not found:
        return None
    order = [int(n) for n in re.findall(r"\d+", found[-1])]
    return order if sorted(order) == list(range(1, count + 1)) else None


def word_count(text: str) -> int:
    return len(text.split())


def claude_caller(effort: str | None = None) -> Caller:
    """Call `claude -p` with everything but the prompt switched off."""
    workdir = tempfile.mkdtemp(prefix="voice-eval-")

    def call(model: str, system: str, user: str) -> tuple[str, float]:
        command = [
            "claude", "-p", "--model", model,
            "--system-prompt", system,
            "--tools", "",
            "--strict-mcp-config",
            "--setting-sources", "",
            "--disable-slash-commands",
            "--output-format", "json",
        ]
        if effort:
            command += ["--effort", effort]
        last_error = ""
        for _ in range(2):
            done = subprocess.run(
                command, input=user, capture_output=True, text=True, cwd=workdir
            )
            try:
                data = json.loads(done.stdout)
            except json.JSONDecodeError:
                last_error = (done.stderr or done.stdout).strip()[:300]
                continue
            if data.get("is_error"):
                last_error = str(data.get("result"))[:300]
                continue
            return str(data.get("result", "")).strip(), float(data.get("total_cost_usd") or 0)
        raise RuntimeError(f"model call failed ({model}): {last_error}")

    return call


BRIEF_SYSTEM = (
    "You turn a piece of writing into a content brief for someone who will "
    "rewrite it from scratch. Output only the brief."
)
BRIEF_USER = """List what this message says as plain bullet points: the facts, numbers, names, decisions and asks.

Rules:
- Neutral wording of your own. Do not reuse the message's phrasing, greeting, sign-off, connectors or emphasis.
- Say nothing about tone, structure, formatting, order or length.
- One fact per bullet, in an order unrelated to the original where possible.

Message:
<message>
{text}
</message>"""

DRAFT_SYSTEM_BASE = (
    "You draft messages that a person will send as themselves. Output only "
    "the message text, ready to send: no preamble, no notes, no alternatives."
)
DRAFT_SYSTEM_CONTEXT = """

The person's own description of how they write follows. Match it.

{context}"""
DRAFT_USER = """Situation: {situation}

Write the message. It should cover these points:
{brief}

Aim for about {words} words."""

SPOT_SYSTEM = "You are a careful reader comparing writing samples. Follow the answer format exactly."
SPOT_USER = """{references}Below are two versions of the same message, A and B. One was written by {author}. The other is an imitation written from a list of the same points.

<A>
{a}
</A>

<B>
{b}
</B>

Which one did the author write? Give your reason in one or two sentences, then end with a line that is exactly `ANSWER: A` or `ANSWER: B`."""

RANK_SYSTEM = SPOT_SYSTEM
RANK_USER = """The reference below is a real message by an author. After it are {count} drafts of the same message written by others from a list of its points.

<reference>
{reference}
</reference>

{drafts}

Rank the drafts from the one that sounds most like the reference's author to the one that sounds least like them. Judge voice only: word choice, rhythm, sentence shape, structure, formatting habits, warmth. Ignore which facts each draft covers.

Give one sentence on what separated the best from the worst, then end with a line like `RANKING: 2,1,3` listing every draft number once, best first."""


def build_context(context_dir: Path, files: Sequence[str]) -> str:
    parts = []
    for filename in files:
        path = context_dir / filename
        if not path.is_file():
            raise FileNotFoundError(f"context file not found: {path}")
        parts.append(path.read_text().strip())
    return "\n\n---\n\n".join(parts)


def references_block(case: Case, cases: Sequence[Case]) -> tuple[str, str]:
    """Other real samples to anchor the judge, and how to name the author."""
    others = [c for c in cases if c.name != case.name]
    same = [c for c in others if c.register == case.register]
    picked = (same + [c for c in others if c not in same])[:MAX_REFERENCES]
    if not picked:
        return "", "a person"
    blocks = "\n\n".join(
        f"<sample>\n{c.text[:REFERENCE_CHARS]}\n</sample>" for c in picked
    )
    return (
        f"Here are other messages by one author:\n\n{blocks}\n\n",
        "the same author as the samples",
    )


def run_eval(
    cases: Sequence[Case],
    arms: dict[str, list[str]],
    context_dir: Path,
    out_dir: Path,
    call: Caller,
    draft_model: str,
    judge_model: str,
    reps: int,
    seed: int,
    workers: int,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    costs: list[float] = []

    def ask(model: str, system: str, user: str) -> str:
        reply, cost = call(model, system, user)
        costs.append(cost)
        return reply

    contexts = {name: build_context(context_dir, files) for name, files in arms.items()}

    with ThreadPoolExecutor(max_workers=workers) as pool:
        briefs = dict(zip(
            (c.name for c in cases),
            pool.map(lambda c: ask(draft_model, BRIEF_SYSTEM, BRIEF_USER.format(text=c.text)), cases),
        ))

        draft_jobs = [(c, arm, rep) for c in cases for arm in arms for rep in range(reps)]

        def draft(job: tuple[Case, str, int]) -> str:
            case, arm, _ = job
            system = DRAFT_SYSTEM_BASE
            if contexts[arm]:
                system += DRAFT_SYSTEM_CONTEXT.format(context=contexts[arm])
            return ask(draft_model, system, DRAFT_USER.format(
                situation=case.situation,
                brief=briefs[case.name],
                words=word_count(case.text),
            ))

        drafts = dict(zip(
            ((c.name, arm, rep) for c, arm, rep in draft_jobs),
            pool.map(draft, draft_jobs),
        ))

        # Decide every shuffle up front so results don't depend on thread order.
        spot_jobs = [(c, arm, rep, rng.random() < 0.5) for c, arm, rep in draft_jobs]
        rank_jobs = []
        for case in cases:
            for rep in range(reps):
                order = list(arms)
                rng.shuffle(order)
                rank_jobs.append((case, rep, order))

        def spot(job: tuple[Case, str, int, bool]) -> dict:
            case, arm, rep, real_is_a = job
            text = drafts[(case.name, arm, rep)]
            references, author = references_block(case, cases)
            a, b = (case.text, text) if real_is_a else (text, case.text)
            reply = ask(judge_model, SPOT_SYSTEM, SPOT_USER.format(
                references=references, author=author, a=a, b=b))
            answer = parse_answer(reply)
            real = "A" if real_is_a else "B"
            return {
                "case": case.name, "register": case.register, "arm": arm, "rep": rep,
                "fooled": None if answer is None else answer != real,
                "judge": reply,
            }

        def rank(job: tuple[Case, int, list[str]]) -> dict:
            case, rep, order = job
            blocks = "\n\n".join(
                f"<draft {i}>\n{drafts[(case.name, arm, rep)]}\n</draft {i}>"
                for i, arm in enumerate(order, 1)
            )
            reply = ask(judge_model, RANK_SYSTEM, RANK_USER.format(
                count=len(order), reference=case.text, drafts=blocks))
            ranking = parse_ranking(reply, len(order))
            return {
                "case": case.name, "register": case.register, "rep": rep,
                "ranks": None if ranking is None else {
                    order[number - 1]: place for place, number in enumerate(ranking, 1)
                },
                "judge": reply,
            }

        spots = list(pool.map(spot, spot_jobs))
        ranks = list(pool.map(rank, rank_jobs)) if len(arms) > 1 else []

    for case in cases:
        case_dir = out_dir / case.name
        case_dir.mkdir(exist_ok=True)
        (case_dir / "brief.md").write_text(briefs[case.name] + "\n")
        for (name, arm, rep), text in drafts.items():
            if name == case.name:
                (case_dir / f"draft-{arm}-{rep}.md").write_text(text + "\n")

    results = {
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "draft_model": draft_model,
        "judge_model": judge_model,
        "reps": reps,
        "seed": seed,
        "arms": arms,
        "cases": [{"name": c.name, "register": c.register, "words": word_count(c.text)} for c in cases],
        "cost_usd": round(sum(costs), 4),
        "calls": len(costs),
        "spots": spots,
        "ranks": ranks,
        "summary": summarize(arms, spots, ranks),
    }
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    (out_dir / "results.md").write_text(render(results))
    return results


def summarize(arms: dict[str, list[str]], spots: Sequence[dict], ranks: Sequence[dict]) -> dict:
    summary = {}
    for arm in arms:
        judged = [s for s in spots if s["arm"] == arm and s["fooled"] is not None]
        places = [r["ranks"][arm] for r in ranks if r["ranks"]]
        summary[arm] = {
            "fooled": sum(1 for s in judged if s["fooled"]),
            "spot_trials": len(judged),
            "mean_rank": round(sum(places) / len(places), 2) if places else None,
            "ranked_first": sum(1 for place in places if place == 1),
            "rank_trials": len(places),
        }
    return summary


def render(results: dict) -> str:
    lines = [
        "# Voice eval",
        "",
        f"- Run: {results['created']}",
        f"- Drafts by `{results['draft_model']}`, judged by `{results['judge_model']}`",
        f"- {len(results['cases'])} cases x {len(results['arms'])} arms x {results['reps']} drafts each",
        f"- {results['calls']} model calls, ${results['cost_usd']:.2f}",
        "",
        "| Arm | Context files | Judge picked the draft as real | Mean rank | Ranked first |",
        "|---|---|---|---|---|",
    ]
    for arm, row in results["summary"].items():
        files = ", ".join(results["arms"][arm]) or "(none)"
        mean = "-" if row["mean_rank"] is None else f"{row['mean_rank']:.2f}"
        lines.append(
            f"| {arm} | {files} | {row['fooled']}/{row['spot_trials']} "
            f"| {mean} | {row['ranked_first']}/{row['rank_trials']} |"
        )
    lines += [
        "",
        "Reading it: in the middle column, half the trials is the ceiling "
        "(the judge can't tell the draft from the real thing) and zero means "
        "the judge always knew. Mean rank runs from 1 (closest to the "
        "author's voice) to the number of arms.",
        "",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--cases", type=Path, default=DEFAULT_CASES,
                        help="directory of case files (real sent writing)")
    parser.add_argument("--context-dir", type=Path, default=None,
                        help="context directory; defaults to PERSONAL_CONTEXT_DIR, then ./context")
    parser.add_argument("--out", type=Path, default=None,
                        help="run directory; defaults to evals/out/<timestamp>")
    parser.add_argument("--arm", action="append", type=parse_arm, default=None,
                        metavar="NAME=FILE,...",
                        help="an arm to test; repeat to replace the default four")
    parser.add_argument("--draft-model", default="sonnet")
    parser.add_argument("--judge-model", default="opus")
    parser.add_argument("--effort", default=None, help="effort level passed to claude")
    parser.add_argument("--reps", type=int, default=2, help="drafts per case per arm")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--workers", type=int, default=6)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    context_dir = args.context_dir or Path(
        os.environ.get("PERSONAL_CONTEXT_DIR") or REPO / "context"
    ).expanduser()
    cases = load_cases(args.cases)
    if not cases:
        print(f"voice-eval: no case files in {args.cases}", file=sys.stderr)
        return 1
    arms = dict(args.arm) if args.arm else DEFAULT_ARMS
    out_dir = args.out or DEFAULT_OUT / datetime.now().strftime("%Y-%m-%d-%H%M%S")
    results = run_eval(
        cases, arms, context_dir, out_dir, claude_caller(args.effort),
        args.draft_model, args.judge_model, args.reps, args.seed, args.workers,
    )
    sys.stdout.write(render(results))
    print(f"Drafts and judge notes: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
