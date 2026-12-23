"""Estimate unfiltered pytest items for the pinned NVIDIA unit tests without importing them.

Only list lengths are inspected. Placeholders, skip-marked items and separate
collection paths count here, independently of runtime success or availability.
"""
import ast
from math import prod
from pathlib import Path


def _parameters(node, sizes):
    for marker in node.decorator_list:
        if isinstance(marker, ast.Call) and ast.unparse(marker.func) == "pytest.mark.parametrize":
            values = marker.args[1]
            if isinstance(values, (ast.List, ast.Tuple)):
                assert not any(isinstance(x, ast.Starred) for x in values.elts)
                yield len(values.elts)
            else:
                # Unknown expressions require manual review on a pin change.
                yield sizes[ast.unparse(values)]


def _per_file(tree, sizes, imported):
    fixtures = {}
    classes = {}
    count = 0

    def method_items(node):
        return prod(_parameters(node, sizes)) * prod(
            fixtures.get(arg.arg, 1) for arg in node.args.args
        )

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for marker in node.decorator_list:
                if isinstance(marker, ast.Call) and ast.unparse(marker.func) == "pytest.fixture":
                    for arg in marker.keywords:
                        if arg.arg == "params":
                            fixtures[node.name] = len(arg.value.elts)
            if node.name.startswith("test_"):
                count += method_items(node)
        elif isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            # TestModelOptGPTModel has three derived test classes at this pin.
            methods = {}
            for base in node.bases:
                methods.update(classes.get(ast.unparse(base), {}))
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name.startswith("test_"):
                    methods[item.name] = method_items(item)
            classes[node.name] = methods
            count += prod(_parameters(node, sizes)) * sum(methods.values())
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name == "TestStaticInferenceEngine":
                    # test_inference re-exports this class under a second pytest node ID.
                    count += imported[alias.name]
    return count, classes


def estimate(root: Path, modules, config_count):
    trees = {name: ast.parse((root / name).read_bytes()) for name in modules}
    sizes = {"get_yaml_files(YAML_DIR)": config_count}
    for tree in trees.values():
        for node in tree.body:
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                name = node.targets[0].id
                if name in {"test_parallel_order", "expert_type", "src_dest_expert_type"}:
                    sizes[name] = len(node.value.elts)
            elif isinstance(node, ast.FunctionDef) and node.name == "local_test_specs":
                values = next(s.value for s in node.body if isinstance(s, ast.Return))
                sizes["local_test_specs()"] = len(values.elts)

    static_engine = trees["tests/unit_tests/inference/engines/test_static_engine.py"]
    _, classes = _per_file(static_engine, sizes, {})
    imported = {"TestStaticInferenceEngine": sum(classes["TestStaticInferenceEngine"].values())}
    estimates = {}
    # test_token_dispatcher adds the True option only with TE >= 2.1.0.
    for name, tree in trees.items():
        estimates[name] = tuple(
            _per_file(tree, dict(sizes, permute_fusion_params=variants), imported)[0]
            for variants in (1, 2)
        )
    return estimates
