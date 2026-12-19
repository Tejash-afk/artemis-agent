"""Record the current artmis-agent checkpoint in a project's STATE.json."""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from validate_project import read_state, records_directory


def write_checkpoint(path, state):
    contents = json.dumps(state, ensure_ascii=False, indent=2) + "\n"
    temporary = NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False
    )
    temporary_path = Path(temporary.name)
    try:
        with temporary:
            temporary.write(contents)
        os.replace(temporary_path, path)
    finally:
        temporary_path.unlink(missing_ok=True)


def nonempty_text(value):
    text = value.strip()
    if not text:
        raise argparse.ArgumentTypeError("expected nonempty text")
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path, help="root of the project")
    parser.add_argument("--summary", required=True, type=nonempty_text)
    parser.add_argument("--next-action", required=True, type=nonempty_text)
    blockers = parser.add_mutually_exclusive_group()
    blockers.add_argument("--blocker", action="append", type=nonempty_text)
    blockers.add_argument("--clear-blockers", action="store_true")
    args = parser.parse_args()

    try:
        path = records_directory(args.project_root) / "STATE.json"
        state = read_state(path)
        state["checkpoint"] = args.summary
        state["next_action"] = args.next_action
        state["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        if args.clear_blockers or args.blocker:
            state["blockers"] = args.blocker or []
        write_checkpoint(path, state)
    except (OSError, ValueError) as error:
        print(f"{args.project_root}: {error}", file=sys.stderr)
        return 1

    print(f"{path}: checkpoint saved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
