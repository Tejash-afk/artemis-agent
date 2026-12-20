"""Validate the task graph and check worker brief approvals."""

import argparse
import hashlib
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


STATUSES = {"pending", "running", "blocked", "failed", "in_review", "complete"}
WORKER_BRIEF_FIELDS = (
    "id", "goal", "role", "milestone", "dependencies", "acceptance_criteria",
    "write_paths", "deliverables", "verification", "worker_brief",
)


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


def review_worker_brief(document, task_id, *, require_approval):
    task = next((item for item in document["tasks"] if item["id"] == task_id), None)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")

    text = task.get("worker_brief")
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"{task_id!r}: a review requires a nonempty inline worker_brief")

    brief = {field: task[field] for field in WORKER_BRIEF_FIELDS if field in task}
    serialized = json.dumps(brief, sort_keys=True, separators=(",", ":"), allow_nan=False)
    revision = hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    if require_approval:
        approval = task.get("worker_approval")
        if not isinstance(approval, dict) or not all(
            isinstance(approval.get(field), str) and approval[field].strip()
            for field in ("approved_by", "approved_at", "source")
        ):
            raise ValueError(f"{task_id!r}: missing user approval and its recorded source")
        if approval.get("revision") != revision:
            raise ValueError(f"{task_id!r}: approval does not match the current brief revision")

    return {"revision": revision, "brief": brief}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task_file", type=Path, help="path to a TASKS.json file")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--review-brief", metavar="TASK_ID", help="show the exact brief and its revision")
    modes.add_argument(
        "--check-approval", metavar="TASK_ID", help="show the brief only if its recorded approval matches"
    )
    args = parser.parse_args()

    try:
        document = read_record_json(args.task_file)
        task_count = validate_tasks(document)
        if args.review_brief is not None or args.check_approval is not None:
            require_approval = args.check_approval is not None
            task_id = args.check_approval if require_approval else args.review_brief
            review = review_worker_brief(document, task_id, require_approval=require_approval)
            print(json.dumps(review, indent=2))
            return 0
    except (OSError, ValueError) as error:
        print(f"{args.task_file}: {error}", file=sys.stderr)
        return 1

    print(f"{args.task_file}: valid graph ({task_count} tasks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
