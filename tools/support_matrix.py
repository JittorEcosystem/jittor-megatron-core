"""Generate the official-only catalog and keep candidate evidence separate from pins."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(ROOT))

from tools.official_pages import render
from tools.upstream_inventory import inspect_sources

BACKENDS = ("cuda", "ascend")


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def load():
    directory = read("support/tasks.json")
    assert next(iter(directory)) == "unit-tests"
    assert len({row["catalog_id"] for row in directory.values()}) == len(directory)
    for key, row in directory.items():
        assert key == ("unit-tests" if row["catalog_id"] == "U-ALL" else row["catalog_id"])
        assert row["zh"].strip() and row["en"].strip()
    # v3 acceptance covers the suite and pretraining. Discovery entries have
    # separate source groups and never inherit the result of a related task.
    tasks = {k: v for k, v in directory.items() if v["kind"] != "official_workflow"}
    scope = read("support/scope.json")
    data = read("support/results.json")
    catalog = read("support/catalog.json")
    provenance = read("support/catalog-provenance.json")
    assert provenance["catalog_sha256"] == hashlib.sha256((ROOT / "support/catalog.json").read_bytes()).hexdigest()
    assert next(iter(tasks)) == "unit-tests" and len(tasks) == 11
    assert all(t["kind"] in {"upstream_unit_suite", "official_training_entry"} for t in tasks.values())
    ids = {t["catalog_id"] for t in tasks.values()}
    assert ids == {t["id"] for t in scope["tasks"]} == {t["id"] for t in catalog["tasks"]}
    assert len(scope["unit_subtasks"]) == 109 and len(data["results"]) == 22
    assert len(data["unit_subtask_results"]) == 218
    assert {(r["task_id"], r["backend"]) for r in data["results"]} == {(tid, b) for tid in ids for b in BACKENDS}
    children = {r["id"]: r for r in scope["unit_subtasks"]}
    assert {(r["task_id"], r["backend"]) for r in data["unit_subtask_results"]} == {(tid, b) for tid in children for b in BACKENDS}
    assert data["candidate_catalog_id"] == catalog["catalog_id"] == scope["catalog_id"]
    assert catalog["counting"]["per_backend_total"] == 11
    assert catalog["counting"]["backend_task_pairs_total"] == 22
    assert children == {s["id"]: s for s in catalog["subtasks"]}
    frozen = {t["id"]: t for t in catalog["tasks"]}
    assert catalog["catalog_id"] == provenance["catalog_id"]
    assert data["upstream_commit"] == scope["upstream_commit"] == catalog["upstream"]["commit"]
    for entry in scope["tasks"]:
        task = frozen[entry["id"]]
        assert entry["sources"] == task["source"]
        assert entry["protocol"] == task.get("protocol", {})
        assert set(entry["published_pin"]) == set(scope["display_devices"])
    metadata = read("compatibility.json")["candidate_validation"]
    for backend in BACKENDS:
        assert metadata[backend] == str(data["candidate_summary"][backend]["fully_verified_candidate"]) + "/11"
        assert metadata["official_unit_modules"][backend] == str(data["unit_subtask_summary"][backend]["fully_verified_candidate"]) + "/109"
    assert data["published_pin_status"] == "unverified"
    assert all(v == "unverified" for t in scope["tasks"] for v in t["published_pin"].values())
    for backend in BACKENDS:
        passed = [r for r in data["results"] if r["backend"] == backend and r["status"] == "fully_verified_candidate"]
        unit_passed = [r for r in data["unit_subtask_results"] if r["backend"] == backend and r["status"] == "fully_verified_candidate"]
        assert data["candidate_summary"][backend] == {"total": 11, "fully_verified_candidate": len(passed), "not_fully_verified": 11-len(passed)}
        assert data["unit_subtask_summary"][backend] == {"total": 109, "fully_verified_candidate": len(unit_passed), "not_fully_verified": 109-len(unit_passed)}
        suite = next(r for r in data["results"] if r["task_id"] == "U-ALL" and r["backend"] == backend)
        assert suite["child_modules_fully_verified"] == len(unit_passed)
        assert suite["status"] != "fully_verified_candidate" or len(unit_passed) == 109
        for row in passed + unit_passed:
            assert row["fallback_count"] == 0 and row["source_manifest"] and row["evidence"]
            manifest = read(row["source_manifest"]["path"])
            assert manifest["raw_manifest_sha256"] == row["source_manifest"]["raw_sha256"]
            for evidence in row["evidence"]:
                review = read(evidence["path"])
                assert review["raw_artifact_sha256"] == evidence["raw_sha256"]
                assert review["candidate_source_manifest_sha256"] == manifest["raw_manifest_sha256"]
                if row in unit_passed:
                    matches = [r for r in review["accepted_modules"] if r["id"] == row["task_id"]]
                    assert len(matches) == 1
                    accepted = matches[0]
                    assert accepted["source_sha256"] == row["source_sha256"] == children[row["task_id"]]["source"][0]["sha256"]
                    assert accepted["collected_cases"] == row["collected_cases"] > 0
                    assert accepted.get("world_size", 1) == row["world_size"]
                    assert accepted["fallback_count"] == 0
    return tasks, scope, data


def pages():
    _, scope, data = load()
    return render(read("support/tasks.json"), scope, data, inspect_sources(ROOT))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()
    for name, text in pages().items():
        path = ROOT / name
        if args.update:
            path.write_text(text, encoding="utf8")
        else:
            assert path.read_text(encoding="utf-8") == text, name + " is stale"
    print("Official navigation entries:", len(read("support/tasks.json")), "· frozen acceptance tasks:", len(read("support/scope.json")["tasks"]))


if __name__ == "__main__":
    main()
