"""Check the layout and structured records of an artmis-agent project."""

import argparse
import sys
from pathlib import Path

from validate_tasks import read_record_json, validate_tasks


RECORD_NAMES = (
    "PROJECT.md",
    "REQUIREMENTS.md",
    "ARCHITECTURE.md",
    "TASKS.json",
    "DECISIONS.md",
    "STATE.json",
    "TEST_REPORT.md",
    "LESSONS.md",
)


def records_directory(project_root):
    root = project_root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"project root is not a directory: {root}")
    directory = root / ".forge"
    if directory.is_symlink() or directory.resolve() != directory:
        raise ValueError(f"expected project-local records directory: {directory}")
    return directory


def require_record(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular project record: {path}")


def read_state(path):
    require_record(path)
    try:
        document = read_record_json(path)
    except ValueError as error:
        raise ValueError(f"STATE.json: {error}") from error
    if not isinstance(document, dict) or "checkpoint" not in document:
        raise ValueError("STATE.json must be an object with a checkpoint field")
    for field in ("checkpoint", "next_action", "updated_at"):
        value = document.get(field)
        if value is not None and not isinstance(value, str):
            raise ValueError(f"STATE.json field {field!r} must be a string or null")
    blockers = document.get("blockers")
    if not isinstance(blockers, list) or not all(isinstance(item, str) for item in blockers):
        raise ValueError("STATE.json blockers must be an array of strings")
    return document


def validate_project(project_root):
    directory = records_directory(project_root)
    for name in RECORD_NAMES:
        require_record(directory / name)

    read_state(directory / "STATE.json")
    task_file = directory / "TASKS.json"
    try:
        return validate_tasks(read_record_json(task_file))
    except ValueError as error:
        raise ValueError(f"TASKS.json: {error}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path, help="root of the project")
    args = parser.parse_args()

    try:
        task_count = validate_project(args.project_root)
    except (OSError, ValueError) as error:
        print(f"{args.project_root}: {error}", file=sys.stderr)
        return 1

    print(f"{args.project_root}: valid project records ({task_count} tasks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
