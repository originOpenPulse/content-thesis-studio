from __future__ import annotations

import argparse
import datetime as dt
import shutil
import sys
from pathlib import Path

REQUIRED_CONFIGS = {
    "configs/sources.yaml": [
        "source_levels:",
        "verification_rules:",
    ],
    "configs/scoring.yaml": [
        "dimensions:",
        "decision_rules:",
        "quality_gates:",
    ],
    "configs/platforms.yaml": [
        "platforms:",
        "youtube_bilibili_long_video:",
        "toutiao_article:",
    ],
}

REQUIRED_REFERENCES = [
    "SKILL.md",
    "references/pipeline.md",
    "references/source-and-scoring.md",
    "references/content-thesis-template.md",
    "references/platform-variant-matrix.md",
    "references/feedback-record-template.md",
]


def project_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for path in [current, *current.parents]:
        if (path / "SKILL.md").exists() and (path / "references").exists():
            return path
    return current


def validate_config(root: Path) -> list[str]:
    errors: list[str] = []
    for relative, required_markers in REQUIRED_CONFIGS.items():
        path = root / relative
        if not path.exists():
            errors.append(f"missing {relative}")
            continue
        text = path.read_text(encoding="utf-8")
        for marker in required_markers:
            if marker not in text:
                errors.append(f"{relative} missing marker: {marker}")
    return errors


def doctor(root: Path) -> list[str]:
    errors = validate_config(root)
    for relative in REQUIRED_REFERENCES:
        if not (root / relative).exists():
            errors.append(f"missing {relative}")
    return errors


def copy_example(root: Path, output_dir: Path) -> Path:
    examples_dir = root / "examples"
    candidates = sorted(examples_dir.glob("*content-thesis-package.md"))
    if not candidates:
        raise FileNotFoundError("no example content thesis package found")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / candidates[0].name
    shutil.copyfile(candidates[0], destination)
    return destination


def write_feedback(output_dir: Path, topic: str, views: str, completion: str, comments: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    slug = topic.lower().replace(" ", "-").replace("/", "-")[:80] or "topic"
    destination = output_dir / f"{today}-{slug}-feedback.md"
    text = f"""# Feedback Record

## Basic Info

- Date: {today}
- Topic: {topic}
- Platform:
- Content format:
- Published at:
- Link:

## Metrics

- Views/reads: {views}
- Completion/average stay: {completion}
- Comments: {comments}

## Review

- Title promise:
- Did content deliver:
- Opening speed:
- Main controversy:
- High-frequency questions:
- Follow-up decision:

## Next Action

- Follow-up angle:
- Sources to verify:
- Reusable judgment:
"""
    destination.write_text(text, encoding="utf-8")
    return destination


def command_validate_config(args: argparse.Namespace) -> int:
    root = project_root(Path(args.root))
    errors = validate_config(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Config validation passed.")
    return 0


def command_doctor(args: argparse.Namespace) -> int:
    root = project_root(Path(args.root))
    errors = doctor(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Project doctor passed.")
    return 0


def command_example(args: argparse.Namespace) -> int:
    root = project_root(Path(args.root))
    destination = copy_example(root, Path(args.output))
    print(f"Example copied to {destination}")
    return 0


def command_feedback(args: argparse.Namespace) -> int:
    destination = write_feedback(
        Path(args.output),
        args.topic,
        args.views,
        args.completion,
        args.comments,
    )
    print(f"Feedback record written to {destination}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="content-thesis",
        description="Utilities for Content Thesis Studio.",
    )
    parser.add_argument("--root", default=".", help="Project root. Defaults to current directory.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate-config", help="Validate config file structure.")
    validate_parser.set_defaults(func=command_validate_config)

    doctor_parser = subparsers.add_parser("doctor", help="Validate required project files.")
    doctor_parser.set_defaults(func=command_doctor)

    example_parser = subparsers.add_parser("example", help="Copy the bundled example package to an output directory.")
    example_parser.add_argument("--output", default="datas", help="Output directory.")
    example_parser.set_defaults(func=command_example)

    feedback_parser = subparsers.add_parser("feedback", help="Create a feedback record skeleton.")
    feedback_parser.add_argument("--output", default="datas/feedback", help="Output directory.")
    feedback_parser.add_argument("--topic", required=True, help="Topic name.")
    feedback_parser.add_argument("--views", default="", help="Views or reads.")
    feedback_parser.add_argument("--completion", default="", help="Completion rate or average stay.")
    feedback_parser.add_argument("--comments", default="", help="Comment count.")
    feedback_parser.set_defaults(func=command_feedback)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
