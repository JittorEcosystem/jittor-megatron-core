"""Generate bilingual pages from the fixed catalog without promoting candidate results."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def load():
    tasks=json.loads((ROOT/"support/tasks.json").read_text());scope=json.loads((ROOT/"support/scope.json").read_text());results=json.loads((ROOT/"support/results.json").read_text())
    assert next(iter(tasks))=="unit-tests" and len(tasks)==19
    assert len(scope["unit_subtasks"])==109 and len(results["results"])==38
    assert set(t["catalog_id"] for t in tasks.values())==set(t["id"] for t in scope["tasks"])
    assert len({(r["task_id"],r["backend"]) for r in results["results"]})==38
    for backend in ("cuda","ascend"):
        passed=[r for r in results["results"] if r["backend"]==backend and r["status"]=="fully_verified_candidate"]
        assert len(passed)==8==results["candidate_summary"][backend]["fully_verified_candidate"]
        for row in passed:
            assert row["fallback_count"]==0 and row["source_manifest"] and row["evidence"]
            manifest=json.loads((ROOT/row["source_manifest"]["path"]).read_text())
            assert manifest["raw_manifest_sha256"]==row["source_manifest"]["raw_sha256"]
            for record in row["evidence"]:
                assert json.loads((ROOT/record["path"]).read_text())["raw_artifact_sha256"]==record["raw_sha256"]
    assert all(v=="unverified" for t in scope["tasks"] for v in t["published_pin"].values())
    return tasks,scope,results

def pages():
    tasks,scope,data=load();by_id={t["id"]:t for t in scope["tasks"]};runs={(r["task_id"],r["backend"]):r for r in data["results"]};out={}
    for language in ("zh","en"):
        en=language=="en";suffix=".en" if en else "";unverified="Unverified" if en else "未验证"
        support=["# "+("Feature and hardware support" if en else "功能与芯片支持"),"",("The released-pin matrix and candidate model evidence are separate. See the linked records." if en else "当前版本锁状态与候选模型证据分别列出，具体配置和源码范围见验证页。"),"","## "+("Official tasks" if en else "官方任务"),"","| Task | CUDA | ROCm | Ascend |","| --- | --- | --- | --- |"]
        def row(task):
            tid=task["catalog_id"];cells=[]
            for device in ("cuda","rocm","ascend"):
                label=unverified
                record=runs.get((tid,device))
                if task["kind"]=="core_model_contract" and record and record["status"]=="fully_verified_candidate":label="Candidate complete" if en else "候选完整验证"
                cells.append(f"[{label}](validation{suffix}.md#task-{tid})")
            return "| "+task[language]+" | "+" | ".join(cells)+" |"
        support.extend(row(t) for t in tasks.values() if t["kind"]!="core_model_contract")
        support += ["","## "+("Core API model contracts — local acceptance recipes" if en else "Core API 模型契约——自建验收配方"),"",("Candidate runs: CUDA8/19, Ascend8/19. These model recipes do not replace official training-entry acceptance." if en else "候选版本已完成 CUDA8/19、Ascend8/19。以下模型配方独立于官方训练入口验收。"),"","| Task | CUDA | ROCm | Ascend |","| --- | --- | --- | --- |"]
        support.extend(row(t) for t in tasks.values() if t["kind"]=="core_model_contract")
        validation=["# "+("Validation records" if en else "验证记录"),"",("Pinned-framework acceptance remains unverified; hashed candidate runs are retained below. Unit-suite internals remain0/109 per backend." if en else "固定框架版本的正式验收仍未完成；已实测候选结果及源码范围保留如下。官方单测内部两端均为0/109模块完整验收。"),""]
        for task in tasks.values():
            tid=task["catalog_id"];selection=by_id[tid]
            validation += [f'<a id="task-{tid}"></a>',"## "+tid+" · "+task[language],"","### "+("Selection" if en else "配置选择"),"","```json",json.dumps(selection,ensure_ascii=False,indent=2),"```","","### "+("Pinned-version results" if en else "固定版本结果"),"","| Device | Result |","| --- | --- |",f"| CUDA | {unverified} |",f"| ROCm | {unverified} |",f"| Ascend | {unverified} |",""]
            selected=[runs[tid,b] for b in ("cuda","ascend") if runs[tid,b]["status"]=="fully_verified_candidate"]
            if selected:
                validation += ["### "+("Candidate execution records" if en else "候选执行记录"),"",("Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend." if en else "使用未合入框架修复完成，早于本集成包初始化；数值参考后端按每条实测记录保留。"),"","| Device | Fields | Max abs error | Fallback | Source | Evidence |","| --- | ---: | ---: | ---: | --- | --- |"]
                for record in selected:
                    link="../../"+record["source_manifest"]["path"]
                    evidence="../../"+record["evidence"][0]["path"]
                    validation.append(f'| {record["backend"]} | {record["trace_fields"]} | {record.get("max_abs","see evidence")} |0| [manifest]({link[3:]}) | [review]({evidence[3:]}) |')
                validation += ["","```json",json.dumps(selected,ensure_ascii=False,indent=2),"```",""]
        out[f"docs/support{suffix}.md"] = chr(10).join(support).rstrip() + chr(10)
        out[f"docs/validation{suffix}.md"] = chr(10).join(validation).rstrip() + chr(10)
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument("--update",action="store_true");a=p.parse_args()
    for name,text in pages().items():
        path=ROOT/name
        if a.update:path.write_text(text,encoding="utf8")
        else:assert path.read_text()==text,name+" is stale"
    print("support matrix:19 tasks, candidate8/19 on CUDA and Ascend; released pin unverified")

if __name__=="__main__":main()
