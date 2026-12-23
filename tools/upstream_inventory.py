"""Reconcile the vendored snapshot and the upstream-only source index with the release."""
import argparse
import ast
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

if __name__ == "__main__" and not __package__:
    from unit_case_inventory import estimate
else:
    from tools.unit_case_inventory import estimate

ROOT = Path(__file__).resolve().parents[1]

# SHA256 over the sorted "relative_path file_sha256\n" rows, taken independently
# from NVIDIA's pinned source archive. Updating a pin requires a fresh census.
ARCHIVE = {
    "unit": "74bd67176d18d48e68d8eb336ec0a2f2343c0e9bd390ee0ef047041ed4216dae",
    "functional": "da3925a481de028297de54e5a7d465013601961c6c8170bd2235f46de426c125",
    "pretrain": "ca14b7b3a9b5ed5d6261f3be6fdbdf40d56ada9b51c20af640157ecc655c1b74",
    "examples": "c8731b54cc87a4bfb3e8dbe7fc50e9ba398423c4c6bff7fd9e749ce522d1de9e",
    "tasks": "3667e57931e671dfd3e1ef6edb6bfd28437b8921f07ad738690808fa0898a77e",
    "plans": "1d4b45fe42caf872960d0d151ef297ed87ea600a2dd40c0e1a0ad6e07ca8387f",
    "outside": "71dc79ab3636c9b2c839798d7cd348b41d1f878e6b9ed74651b437cdef99ec62",
}
SHARED = {
    "inference-utils", "multimodal-utils", "modelopt-config",
    "task-utils", "pipelines", "legacy", "recipes", "ci",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def definitions(source):
    """Count direct definitions before parametrization, including async tests."""
    tree = ast.parse(source)
    names, empty = [], []
    for parent in [tree] + [n for n in tree.body if isinstance(n, ast.ClassDef)
                            and n.name.startswith("Test")]:
        for node in parent.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
                name = (parent.name + "::" if parent is not tree else "") + node.name
                names.append(name)
                if all(isinstance(n, ast.Pass) or
                       (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)) for n in node.body):
                    empty.append(name)
    return names, empty


def group_name(path):
    if path.startswith("tests/unit_tests/") and Path(path).match("test_*.py"):
        return "unit"
    if path.startswith("tests/functional_tests/test_cases/") and path.endswith("/model_config.yaml"):
        return "functional"
    if "/" not in path and Path(path).match("pretrain_*.py"):
        return "pretrain"
    if path.startswith("examples/") and path.endswith((".sh", ".py")):
        return "examples"
    if path.startswith("tasks/") and path.endswith(".py"):
        return "tasks"
    if path.startswith(("megatron/legacy/", "tests/functional_tests/python_test_utils/")) and Path(path).match("test_*.py"):
        return "outside"
    if path.startswith(("tests/test_utils/recipes/", ".gitlab/stages/")):
        return "plans"
    return None


def inspect_sources(root=ROOT):
    lock = read(root / "upstream/lock.json")
    index = read(root / "support/source-index.json")
    tasks = read(root / "support/tasks.json")
    catalog = read(root / "support/catalog.json")
    compat = read(root / "compatibility.json")
    assert lock["repository"] == "https://github.com/NVIDIA/Megatron-LM"
    assert lock["commit"] == index["commit"] == compat["upstream"]["source_commit"]
    assert catalog["upstream"]["commit"] == lock["commit"]
    groups = index["groups"]
    files = dict(lock["files"])
    workflows = {key for key, row in tasks.items() if row["kind"] == "official_workflow"}
    assert (SHARED | workflows) <= groups.keys() <= (SHARED | tasks.keys())
    for key, sources in groups.items():
        assert sources
        for path, digest in sources.items():
            assert path not in files, path
            assert all(p not in ("", ".", "..") for p in path.split("/")), path
            files[path] = digest
    for key, task in tasks.items():
        if task["kind"] == "official_workflow":
            assert task["source"] in groups[key], key
            assert group_name(task["source"]) in ("examples", "tasks")
    counts = {}
    for category, expected in ARCHIVE.items():
        paths = sorted(p for p in files if group_name(p) == category)
        rows = "".join(f"{p} {files[p]}\n" for p in paths)
        assert sha256(rows.encode()).hexdigest() == expected, category
        counts[category] = len(paths)

    inv = catalog["inventory"]
    configs = inv["official_functional_configs"]
    assert len(configs) == len({v["path"] for v in configs}) == counts["functional"]
    assert all(group_name(c["path"]) == "functional" and files[c["path"]] == c["sha256"] for c in configs)
    # Only explicit products[].test_case references count. Do not infer CI
    # membership from directory names or count environment combinations.
    plans = index["recipe_entries"]
    assert set(plans) == set(groups["recipes"]) - {"tests/test_utils/recipes/unit-tests.yaml"}
    named = {}
    for recipe, entries in plans.items():
        for name, line in entries.items():
            assert name not in named and isinstance(line, int) and line > 0
            named[name] = (recipe, line)
    assert len(named) == 144 and set(named) <= {c["name"] for c in configs}
    assert len({c["name"] for c in configs}) == len(configs)
    modules = {t["source"][0]["path"]: t for t in catalog["subtasks"]}
    exclusions = {t["source"]["path"] for t in inv["excluded_non_test_files"]}
    active, placeholders, nested = {}, {}, {}
    for path in sorted(files):
        if group_name(path) != "unit":
            continue
        names, empty = definitions((root / "upstream" / path).read_bytes())
        if names:
            task = modules[path]
            assert task["source"][0]["sha256"] == files[path]
            old = task["test_function_definitions"]
            # v3 also recorded locally defined helpers within test bodies.
            assert Counter(names) == Counter(n for n in old if not any(
                n.startswith(parent + "::") for parent in names))
            if len(old) != len(names):
                nested[path] = sorted((Counter(old) - Counter(names)).elements())
            active[path] = len(names)
            if empty:
                placeholders[path] = empty
        else:
            assert path in exclusions
    assert active.keys() == modules.keys()
    assert len(active) + len(exclusions) == counts["unit"]
    counts.update(modules=len(active), definitions=sum(active.values()),
                  empty=sum(map(len, placeholders.values())), nested=sum(map(len, nested.values())))
    assert counts["definitions"] + counts["nested"] == inv["static_test_function_definitions"]
    estimates = estimate(root / "upstream", active, counts["functional"])
    return dict(estimates=estimates, counts=counts, groups=groups, files=files, active=active, empty=placeholders, named=named,
                excluded=sorted(exclusions), nested=nested, configs=configs, lock=lock)


def check(source_root=None):
    info = inspect_sources()
    lock = info["lock"]
    for path, expected in lock["files"].items():
        assert sha256((ROOT / "upstream" / path).read_bytes()).hexdigest() == expected, path
    actual = {p.relative_to(ROOT / "upstream").as_posix() for p in (ROOT / "upstream").rglob("*")
              if p.is_file() and p.name not in {"lock.json", "catalog.json"}}
    assert actual == set(lock["files"])
    if source_root:
        for path, expected in info["files"].items():
            assert sha256((source_root / path).read_bytes()).hexdigest() == expected, path
        yaml_files = set((source_root / "tests/functional_tests/test_cases").rglob("*.yaml"))
        assert yaml_files == {source_root / row["path"] for row in info["configs"]}
        for name, (recipe, line) in info["named"].items():
            row = (source_root / recipe).read_text(encoding="utf-8").splitlines()[line - 1]
            assert row.strip() == f"- test_case: [{name}]", (recipe, line, name)
        for glob in ("tests/unit_tests/**/test_*.py", "tests/functional_tests/test_cases/**/model_config.yaml",
                     "pretrain_*.py", "examples/**/*.py", "examples/**/*.sh", "tasks/**/*.py",
                     "megatron/legacy/**/tests/test_*.py", "tests/functional_tests/python_test_utils/test_*.py"):
            for path in source_root.glob(glob):
                assert path.relative_to(source_root).as_posix() in info["files"], path
        print("External source files checked:", len(info["files"]))
    return len(actual)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, help="Complete pinned NVIDIA checkout")
    print("Upstream snapshots verified:", check(parser.parse_args().source_root))
