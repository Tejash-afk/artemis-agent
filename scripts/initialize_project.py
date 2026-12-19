"""Create missing artmis-agent project records from the bundled templates."""

import argparse
import sys
from pathlib import Path

from validate_project import RECORD_NAMES, records_directory, require_record


TEMPLATES = Path(__file__).resolve().parent.parent / "assets" / "project-templates"


def initialize_project(project_root):
    directory = records_directory(project_root)
    templates = {name: (TEMPLATES / name).read_bytes() for name in RECORD_NAMES}
    directory.mkdir(exist_ok=True)
    created = []
    for name, contents in templates.items():
        path = directory / name
        try:
            record = path.open("xb")
        except FileExistsError:
            require_record(path)
            continue

        try:
            with record:
                record.write(contents)
        except OSError:
            path.unlink(missing_ok=True)
            raise
        created.append(name)

    return created


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path, help="root of an existing project")
    args = parser.parse_args()

    try:
        created = initialize_project(args.project_root)
    except (OSError, ValueError) as error:
        print(f"{args.project_root}: {error}", file=sys.stderr)
        return 1

    print(f"{args.project_root}: created {len(created)} missing project records")
    return 0


if __name__ == "__main__":
    sys.exit(main())
