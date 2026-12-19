"""Validate the task graph in an artmis-agent task file."""

import argparse
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


STATUSES = {"pending", "running", "blocked", "failed", "in_review", "complete"}


def unique_fields(pairs):
    document = {}
    for key, value in pairs:
        if key in document:
            raise ValueError(f"duplicate field {key!r}")
        document[key] = value
    return document


def read_record_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)


def is_task_id(value):
    return isinstance(value, str) and bool(value) and value == value.strip()


def validate_tasks(document):
    if not isinstance(document, dict) or not isinstance(document.get("tasks"), list):
        raise ValueError("expected an object containing a tasks array")

    graph = {}
    for index, task in enumerate(document["tasks"]):
        if not isinstance(task, dict) or not is_task_id(task.get("id")):
            raise ValueError(f"tasks[{index}] needs a nonempty string ID without surrounding whitespace")

        task_id = task["id"]
        if task_id in graph:
            raise ValueError(f"duplicate task ID {task_id!r}")

        dependencies = task.get("dependencies")
        if not isinstance(dependencies, list) or not all(
            is_task_id(dependency) for dependency in dependencies
        ):
            raise ValueError(f"{task_id!r}: dependencies must be an array of task IDs")
        if len(dependencies) != len(set(dependencies)):
            raise ValueError(f"{task_id!r}: duplicate dependency")

        status = task.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            allowed = ", ".join(sorted(STATUSES))
            raise ValueError(f"{task_id!r}: status must be one of {allowed}")

        graph[task_id] = dependencies

    for task_id, dependencies in graph.items():
        for dependency in dependencies:
            if dependency not in graph:
                raise ValueError(f"{task_id!r}: unknown dependency {dependency!r}")

    try:
        TopologicalSorter(graph).prepare()
    except CycleError as error:
        cycle = " -> ".join(repr(task_id) for task_id in error.args[1])
        raise ValueError(f"dependency cycle: {cycle}") from error

    return len(graph)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task_file", type=Path, help="path to a TASKS.json file")
    args = parser.parse_args()

    try:
        document = read_record_json(args.task_file)
        task_count = validate_tasks(document)
    except (OSError, ValueError) as error:
        print(f"{args.task_file}: {error}", file=sys.stderr)
        return 1

    print(f"{args.task_file}: valid graph ({task_count} tasks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
