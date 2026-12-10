"""Generate the official-only catalog and keep candidate evidence separate from pins."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKENDS = ("cuda", "ascend")


def read(path):
    return json.loads((ROOT / path).read_text())


def load():
    tasks = read("support/tasks.json")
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
    tasks, scope, data = load()
    selections = {t["id"]: t for t in scope["tasks"]}
    out = {}
    counts = {b: data["unit_subtask_summary"][b]["fully_verified_candidate"] for b in BACKENDS}
    for language in ("zh", "en"):
        en = language == "en"
        suffix = ".en" if en else ""
        unverified = "Unverified" if en else "未验证"
        support = ["# " + ("Feature and hardware support" if en else "功能与芯片支持"), "",
                   ("Official-only catalog: 11 tasks per backend, one unit suite and ten training entries." if en else "只统计官方任务，每端 11 项：1 个官方单测套件、10 个官方训练入口。"), "",
                   ("Parent acceptance: CUDA 0/11, Ascend 0/11. The pinned framework remains unverified." if en else "主任务完整验收：CUDA 0/11、Ascend 0/11；固定框架发布版本仍未验收。"), "",
                   "| Task | CUDA | ROCm | Ascend |", "| --- | --- | --- | --- |"]
        for task in tasks.values():
            tid = task["catalog_id"]
            support.append("| " + task[language] + " | " + " | ".join(f"[{unverified}](validation{suffix}.md#task-{tid})" for _ in range(3)) + " |")
        support += ["", "## " + ("Official unit-module child progress" if en else "官方单测模块子进度"), "",
                    (f"Candidate complete modules: CUDA {counts['cuda']}/109; Ascend {counts['ascend']}/109. These children do not add parent tasks or complete U-ALL. Candidate source hashes and full-module evidence are linked below." if en else f"候选源码完整通过模块：CUDA {counts['cuda']}/109、Ascend {counts['ascend']}/109。子进度不增加主任务数，也不代表 U-ALL 已完成；源码范围及完整文件证据见验证页。"), "",
                    f"[{'Module evidence' if en else '模块验证明细'}](validation{suffix}.md#official-unit-modules)", ""]
        validation = ["# " + ("Validation records" if en else "验证记录"), "",
                      ("Only unchanged official entries and complete original test modules count. CLI help is diagnostic. Unmerged candidate source results do not grant released-pin support." if en else "只验收官方入口及原始官方文件的全部必测断言；CLI 帮助只作诊断。未合入候选源码的结果不授予固定发布版本支持。"), "",
                      '<a id="official-unit-modules"></a>', "## " + ("Official unit modules" if en else "官方单测模块"), "",
                      (f"CUDA {counts['cuda']}/109; Ascend {counts['ascend']}/109. Native PyTorch and Jittor ran the same full file and collected test IDs. World size is recorded; host-only assertions remain host-only. Fallback count is zero for every accepted Jittor module." if en else f"CUDA {counts['cuda']}/109、Ascend {counts['ascend']}/109。PyTorch 与 Jittor 执行相同完整文件及测试 ID；每条保留卡数，源码中仅使用 CPU 的断言仍按 CPU 范围记录。已验收模块的 Jittor 回退均为 0。"), "",
                      ("A version-scoped availability guard handles genuinely absent optional Transformer Engine. It provides no replacement TE operators. See the source manifest and review hashes." if en else "使用版本限定的可用性守卫处理确实未安装的可选 Transformer Engine，未提供替代 TE 算子。具体源码与证据哈希见各条记录。"), "",
                      "| Module | Backend | World | Cases | Source | Evidence |", "| --- | --- | ---: | ---: | --- | --- |"]
        for row in data["unit_subtask_results"]:
            if row["status"] != "fully_verified_candidate":
                continue
            source = f'../{row["source_manifest"]["path"]}'
            evidence = f'../{row["evidence"][0]["path"]}'
            validation.append(f'| {row["task_id"]} | {row["backend"]} | {row["world_size"]} | {row["collected_cases"]} | [manifest]({source}) | [review]({evidence}) |')
        validation += ["", ("Remaining modules are unverified, failed, skipped or blocked and remain in the denominator. The JSON records retain all 109 modules for both backends." if en else "其余模块尚未验证、失败、跳过或阻塞，仍保留在分母。JSON 保留两端全部 109 个模块。"), ""]
        for task in tasks.values():
            tid = task["catalog_id"]
            validation += [f'<a id="task-{tid}"></a>', "## " + tid + " · " + task[language], "",
                           "### " + ("Selection" if en else "配置选择"), "", "```json", json.dumps(selections[tid], ensure_ascii=False, indent=2), "```", "",
                           "### " + ("Pinned-version results" if en else "固定版本结果"), "", "| Device | Result |", "| --- | --- |",
                           f"| CUDA | {unverified} |", f"| ROCm | {unverified} |", f"| Ascend | {unverified} |", ""]
        out[f"docs/support{suffix}.md"] = "\n".join(support).rstrip() + "\n"
        out[f"docs/validation{suffix}.md"] = "\n".join(validation).rstrip() + "\n"
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args()
    for name, text in pages().items():
        path = ROOT / name
        if args.update:
            path.write_text(text, encoding="utf8")
        else:
            assert path.read_text() == text, name + " is stale"
    print("support matrix: 11 official tasks per backend; 109 unit children; released pin unverified")


if __name__ == "__main__":
    main()
