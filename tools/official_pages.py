"""Render paired navigation, validation details and upstream file listings."""
from collections import Counter, defaultdict
from pathlib import PurePosixPath
from urllib.parse import quote

DEVICES = {"cuda": "NVIDIA / CUDA", "rocm": "AMD / ROCm", "ascend": "Ascend"}
SHARED = {
    "inference-utils": ("推理辅助代码", "Inference utilities"),
    "multimodal-utils": ("多模态数据及模型组件", "Multimodal data and model components"),
    "modelopt-config": ("ModelOpt 启动配置", "ModelOpt launch settings"),
    "task-utils": ("下游任务的共用入口及工具", "Shared entry points and task utilities"),
    "pipelines": ("功能测试执行脚本", "Functional test runners"),
    "recipes": ("公开测试计划", "Public test recipes"),
    "ci": ("上游测试流程", "Upstream CI stages"),
    "legacy": ("旧版 Megatron 测试", "Legacy Megatron tests"),
}
TYPES = {
    "regular": ("常规测试", "Regular"),
    "ckpt-resume": ("检查点续训", "Checkpoint resume"),
    "frozen-resume": ("冻结参数后续训", "Frozen resume"),
    "release": ("发布测试", "Release"),
}


def anchor(name):
    return f'<a id="{name}"></a>'


def render(directory, scope, data, index):
    result = {}
    for lang in ("zh", "en"):
        page = Pages(lang, directory, scope, data, index)
        for key, lines in (("support", page.support()), ("validation", page.validation()),
                           ("sources", page.sources())):
            result["docs/" + page.file(key)] = "\n".join(lines).rstrip() + "\n"
    return result


class Pages:
    def __init__(self, lang, directory, scope, data, index):
        self.lang = lang
        self.en = lang == "en"
        self.tasks = {t["catalog_id"]: t for t in directory.values()}
        self.baseline = {t["id"]: t for t in scope["tasks"]}
        self.modules = scope["unit_subtasks"]
        self.records = {(r["task_id"], r["backend"]): r for r in data["unit_subtask_results"]}
        self.index = index
        self.groups = index["groups"]
        self.n = index["counts"]
        self.base = index["lock"]["repository"]
        self.commit = index["lock"]["commit"]
        self.counts = {b: s["fully_verified_candidate"] for b, s in data["unit_subtask_summary"].items()}
        self.families = defaultdict(list)
        for cfg in index["configs"]:
            self.families[cfg["family"]].append(cfg)
        self.states = {"unverified": self.tr("未验证", "Unverified")}

    def tr(self, zh, en):
        return en if self.en else zh

    def file(self, name):
        return name + (".en.md" if self.en else ".md")

    def head(self, key, zh, en):
        links = {"support": ("功能支持", "Support"), "testing": ("验收标准", "Acceptance"),
                 "validation": ("验证记录", "Validation"), "sources": ("官方来源", "Sources")}
        return ["# " + self.tr(zh, en), "", f"[中文]({key}.md) · [English]({key}.en.md)", "",
                " · ".join(f"[{self.tr(*pair)}]({self.file(k)})" for k, pair in links.items() if k != key), ""]

    def upstream(self, path, title=None, directory=False, line=None):
        kind = "tree" if directory else "blob"
        if not directory:
            assert path in self.index["files"], path
        else:
            assert any(p.startswith(path + "/") for p in self.index["files"]), path
        suffix = f"#L{line}" if line is not None else ""
        return f"[{title or path}]({self.base}/{kind}/{self.commit}/{quote(path, safe='/')}{suffix})"

    def official(self, tid):
        if tid == "U-ALL":
            return "tests/unit_tests"
        if tid in self.baseline:
            return self.baseline[tid]["sources"][0]["path"]
        return self.tasks[tid]["source"]

    def status(self, tid, device):
        if tid not in self.baseline:
            return self.states["unverified"]
        return self.states[self.baseline[tid]["published_pin"][device]]

    def nav(self, tid, label):
        return f"[{label}]({self.file('validation')}#task-{tid})"

    def support(self):
        out = self.head("support", "功能与芯片支持", "Feature and hardware support")
        version = self.index["lock"]["version"]
        root = f"[Megatron Core {version}]({self.base}/tree/{self.commit})"
        out += [root + self.tr("。点击任务名查看 NVIDIA 原始代码，点击芯片状态查看验证范围。",
                               ". Select a task for the original NVIDIA source or a device status for the validation scope."), "",
                self.tr("表中状态对应仓库锁定的框架版本。候选源码的单测记录单独列出。",
                        "Device status refers to the pinned framework. Candidate unit results are listed separately."), ""]
        modules, definitions = self.n["modules"], self.n["definitions"]
        configs, named = self.n["functional"], len(self.index["named"])
        src = self.file("sources")
        out += [self.tr(
            f"[{modules} 个单测文件]({src})共定义 {definitions} 个测试函数和方法，含 {self.n['empty']} 个空占位。另有 [{configs} 份功能测试配置]({src}#functional-configs)，其中 {named} 份在公开测试计划中直接列名。",
            f"[{modules} unit test files]({src}) define {definitions} test functions and methods, including {self.n['empty']} empty placeholders. Public recipes name {named} of the [{configs} functional test configurations]({src}#functional-configs)."), ""]
        out += [self.tr(
            f"[查看参数展开后的用例数及计算方法]({src}#expanded-items)",
            f"[How parameterized cases are counted]({src}#expanded-items)"), ""]
        blocks = [
            ("单测与官方预训练入口", "Unit tests and pretraining entry points", list(self.baseline)),
            ("训练、推理与部署示例", "Training, inference and deployment examples",
             [k for k in self.tasks if k.startswith("E")]),
            ("下游应用与论文实验", "Downstream applications and research experiments",
             [k for k in self.tasks if k.startswith("D")]),
        ]
        for i, (zh, en, ids) in enumerate(blocks):
            out += ["## " + self.tr(zh, en), ""]
            if i == 0:
                n = len(self.baseline)
                out += [self.tr(f"原验收清单共 {n} 项，单测按一个套件统计，另有 {n-1} 个预训练入口。",
                                f"The original {n} acceptance tasks cover one unit suite and {n-1} pretraining entry points."), ""]
            if i == 1:
                n = len(self.tasks) - len(self.baseline)
                out += [self.tr(f"以下两表按用途归为 {n} 组。相同任务的模型和启动配置合并展示，这些分组单独跟踪，不改变原验收范围。",
                                f"The next two tables group related models and launchers into {n} workflows. They are tracked separately from the original acceptance scope."), ""]
            out += ["| " + self.tr("任务", "Task") + " | " + " | ".join(DEVICES.values()) + " |", "|---|---|---|---|"]
            for tid, task in self.tasks.items():
                if tid not in ids:
                    continue
                link = self.upstream(self.official(tid), task[self.lang], tid == "U-ALL")
                cells = [self.nav(tid, self.status(tid, chip)) for chip in DEVICES]
                out.append("| " + " | ".join([link, *cells]) + " |")
            out.append("")
            if i == 0:
                link = self.file("validation") + "#official-unit-modules"
                counts = f"CUDA {self.counts['cuda']}/{self.n['modules']} · Ascend {self.counts['ascend']}/{self.n['modules']}"
                out += [self.tr(f"本分支已收录的[候选源码单测记录]({link})覆盖 {counts}。按完整文件计数。",
                                f"[Candidate records in this branch]({link}) cover {counts}, counted by complete test file."), ""]
        return out

    def unit_cell(self, tid, backend):
        row = self.records[tid, backend]
        if row["status"] != "fully_verified_candidate":
            return self.tr("未收录", "No record")
        cases, world = row["collected_cases"], row["world_size"]
        en_cases = "case" if cases == 1 else "cases"
        en_ranks = "rank" if world == 1 else "ranks"
        value = self.tr(f"{cases} 个用例，{world} 个进程", f"{cases} {en_cases}, {world} {en_ranks}")
        links = [f"[{self.tr('记录','Review')}](../{e['path']})" for e in row["evidence"]]
        links.append(f"[{self.tr('源码清单','Manifest')}](../{row['source_manifest']['path']})")
        return value + " · " + " · ".join(links)

    def validation(self):
        out = self.head("validation", "验证记录", "Validation records")
        out += [self.tr("设备表只展示固定版本的验收结果。候选源码与正式版本分开记录。",
                        "Device tables show acceptance for the pinned release. Candidate builds have separate records."), ""]
        out += [self.tr(
            "查看[验收标准](testing.md)、[原始验收配置](../support/scope.json)与[已收录证据清单](../support/results.json)。",
            "See [acceptance criteria](testing.en.md), [original specifications](../support/scope.json) and [recorded evidence](../support/results.json)."), ""]
        out += [self.tr(
            "[直接查看候选源码的单测明细](#official-unit-modules)",
            "[Jump to candidate unit test records](#official-unit-modules)"), ""]
        for tid, task in self.tasks.items():
            path = self.official(tid)
            src = self.upstream(path, directory=tid == "U-ALL")
            out += [anchor("task-" + tid), f"## {tid} · {task[self.lang]}", "", src, ""]
            if tid == "U-ALL":
                out += [self.tr(f"全部 {self.n['modules']} 个模块的必测用例通过后，才计为套件通过。[查看候选源码逐文件结果](#official-unit-modules)。",
                                f"Acceptance requires all mandatory cases in {self.n['modules']} modules. [Candidate results by file](#official-unit-modules)."), ""]
            elif tid in self.baseline:
                p = self.baseline[tid]["protocol"]
                steps, resume = p["training_steps"], p["continuation_steps"]
                out += [self.tr(f"按官方配置训练 {steps} 步，至少评估一次，保存检查点后用新进程续训 {resume} 步。与原生 PyTorch 对照损失、参数更新及恢复结果。",
                                f"Train for {steps} steps, evaluate at least once, save a checkpoint and resume for {resume} steps in a new process. Compare loss, updates and restored state against native PyTorch."), ""]
            else:
                out += [self.tr("目前仅收录官方入口及相关脚本，尚无独立设备验收记录。",
                                "The official entry and related files are indexed. No device verification has been recorded for this workflow."), ""]
            if tid in self.groups:
                out += [f"[{self.tr('相关官方文件','Related upstream files')}]({self.file('sources')}#source-{tid})", ""]
            variants = [f"[{k}]({self.file('sources')}#config-{k})" for k, rows in self.families.items()
                        if any(tid in r["parent_task_ids"] for r in rows)]
            if variants:
                out += [self.tr("相关功能测试配置", "Related test configurations") + " · " + " · ".join(variants), ""]
            out += ["| " + " | ".join(DEVICES.values()) + " |", "|---|---|---|",
                    "| " + " | ".join(self.status(tid, d) for d in DEVICES) + " |", ""]
        out += [anchor("official-unit-modules"), "## " + self.tr("候选源码单测明细", "Candidate unit test records"), "",
                self.tr("下表列出本分支全部单测模块。在有记录的项目上，原生 PyTorch 与 Jittor 运行相同文件及用例，Jittor 回退为零。纯主机断言只覆盖主机行为。未收录表示本分支没有完整证据。",
                        "All modules are listed. For recorded modules, native PyTorch and Jittor ran the same files and case IDs with zero Jittor fallbacks. Host-only assertions cover host behavior only. A missing record means this branch lacks complete evidence."), "",
                self.tr(
                    "本页收录的[昇腾历史记录](../support/evidence/official-ascend-modules-20261210.json)以原生 PyTorch 在 CUDA 上运行的相同用例为参照。它们只说明候选版本的执行情况，仍需在昇腾上完成同设备对照。",
                    "The [archived Ascend results](../support/evidence/official-ascend-modules-20261210.json) use matching native PyTorch cases on CUDA as a reference. Same-device comparison on Ascend is still pending."), "",
                self.tr("候选版本检查可选依赖 Transformer Engine 是否可用。未安装时不替代其算子。",
                        "The candidate checks for optional Transformer Engine availability without substituting its operators."), "",
                self.tr("预计用例数按运行前的[参数展开规则](sources.md#expanded-items)计算。两个数分别对应置换融合参数有一个和两个选项的情形。",
                        "Estimates use the [parameter expansion rules](sources.en.md#expanded-items). Two numbers indicate one or two permutation fusion choices respectively."), "",
                self.tr("| 编号 | NVIDIA 单测文件 | 定义数 | 预计用例数 | CUDA 候选记录 | Ascend 候选记录 |",
                        "| ID | NVIDIA unit test file | Definitions | Estimated cases | CUDA candidate | Ascend candidate |"),
                "|---|---|---:|---:|---|---|"]
        for t in self.modules:
            tid = t["id"]
            path = t["source"][0]["path"]
            name = path.removeprefix("tests/unit_tests/")
            low, high = self.index["estimates"][path]
            estimate = str(low) if low == high else f"{low} / {high}"
            out.append(f"| {anchor('unit-' + tid)}{tid} | {self.upstream(path, name)} | {self.index['active'][path]} | "
                       f"{estimate} | {self.unit_cell(tid, 'cuda')} | {self.unit_cell(tid, 'ascend')} |")
        return out

    def sources(self):
        out = self.head("sources", "官方测试与示例索引", "Upstream tests and examples")
        n = self.n
        version = self.index["lock"]["version"]
        out += [f"[NVIDIA Megatron-LM · {version} · {self.commit[:12]}]({self.base}/tree/{self.commit})", "",
                self.tr("下列数字分别统计文件、定义和配置，不能相加当成测试用例总数。",
                        "Files, definitions and configurations measure different things. They cannot be added to obtain a test count."), "",
                self.tr("| 官方目录 | 数量 | 统计范围 |", "| Upstream directory | Count | Scope |"), "|---|---:|---|"]
        for path, k, zh, en in [
                ("tests/unit_tests", "unit", f"匹配 `test_*.py`，其中 {n['modules']} 个文件含测试定义",
                 f"Files matching `test_*.py`, of which {n['modules']} contain test definitions"),
                ("tests/functional_tests/test_cases", "functional", "按 `model_config.yaml` 文件计数", "One per `model_config.yaml`"),
                ("examples", "examples", "Python 和 Shell 文件，包含启动脚本和辅助文件", "Python and shell files, including launchers and helpers"),
                ("tasks", "tasks", "下游任务与工具的 Python 文件", "Python files for downstream tasks and utilities")]:
            out.append(f"| {self.upstream(path,directory=True)} | {n[k]} | {self.tr(zh,en)} |")
        pretraining = self.tr("根目录的预训练脚本", "Root pretraining scripts")
        note = self.tr("按 `pretrain_*.py` 文件计数", "One per `pretrain_*.py` file")
        out.append(f"| [{pretraining}]({self.file('support')}) | {n['pretrain']} | {note} |")
        detail = self.file("validation") + "#official-unit-modules"
        out += ["", self.tr(f"[逐文件查看 {n['modules']} 个单测模块]({detail}) · [功能测试配置](#functional-configs) · [示例与任务脚本](#scripts)",
                            f"[All {n['modules']} unit modules]({detail}) · [Functional test configurations](#functional-configs) · [Examples and task scripts](#scripts)"), "",
                "## " + self.tr("如何计算单测数量", "How unit tests are counted"), "",
                self.tr(f"模块顶层和 Test 类直接定义了 {n['definitions']} 个 `test_` 函数或方法，其中 {n['empty']} 个只有空函数体或说明文字。旧清单还计入了 {n['nested']} 个嵌套辅助函数。参数化会展开用例，依赖和硬件会影响收集与跳过情况。实际用例数以相应环境的 pytest 记录为准。",
                        f"Modules and Test classes directly define {n['definitions']} `test_` functions or methods, including {n['empty']} empty placeholders. The historical catalog also included {n['nested']} nested helpers. Parametrization expands cases, and dependencies and hardware affect collection and skips. Use the pytest report for the actual case count in each environment."), ""]
        recipe = self.upstream("tests/test_utils/recipes/unit-tests.yaml", self.tr("官方单测计划", "Unit test recipe"))
        out += [self.tr(f"{recipe}将单测分为 6 组执行。不同运行环境会筛选不同标记的用例。",
                        f"The {recipe} splits the suite into six groups. Each environment filters tests by marker."), "",
                "### " + self.tr("没有活动测试定义的文件", "Files without active test definitions"), ""]
        for path in self.index["excluded"]:
            reason = (self.tr("共用测试工具", "Shared utilities") if path.endswith("/test_utilities.py")
                      else self.tr("测试正文已注释或位于字符串内", "Tests are commented out or enclosed in strings"))
            out.append(f"- {self.upstream(path)} · {reason}")
        for key, zh, en in [("empty", "空占位", "Empty placeholders"),
                            ("nested", "嵌套辅助函数", "Nested helpers")]:
            out += ["", "### " + self.tr(zh, en), ""]
            for path, names in self.index[key].items():
                out.append(f"- {self.upstream(path, PurePosixPath(path).name)} · " + ", ".join(names))
        low, high = (sum(items) for items in zip(*self.index["estimates"].values()))
        model = "tests/unit_tests/test_model_configs.py"
        example = self.upstream(model, "test_model_configs.py")
        dispatcher = self.upstream("tests/unit_tests/transformer/moe/test_token_dispatcher.py",
                                   "permute_fusion_params")
        expanded = self.index["estimates"][model][0]
        out += ["", anchor("expanded-items"), "## " + self.tr("参数展开后的用例数", "Expanded test cases"), "",
                self.tr(f"例如，{example} 只有 1 个测试函数。它针对 {n['functional']} 份配置分别检查 3 个指标，展开后有 {expanded} 个用例。",
                        f"For example, {example} has one test function. It checks three metrics for each of {n['functional']} configurations, yielding {expanded} cases."), "",
                self.tr(f"假设全部依赖均能导入，且未按标记筛选，预计收集 **{low:,}** 个用例。若 Transformer Engine 达到 2.1.0 或更高版本，两个 MoE 文件会为 {dispatcher} 增加一个选项，预计收集 **{high:,}** 个用例。",
                        f"With all imports available and no marker filters, the estimate is **{low:,}** items. With Transformer Engine 2.1.0 or later, two MoE files add a second {dispatcher} option, giving **{high:,}** items."), "",
                self.tr(f"[逐文件估算]({detail})包含参数化、测试夹具的参数、继承或导入后再次收集的测试类、空占位和可能跳过的用例。实际收集数及通过数请以[目标环境中的测试记录]({self.file('testing')})为准。",
                        f"[Per-file estimates]({detail}) include parametrization, fixture variants, inherited and re-exported tests, empty placeholders and items that may be skipped. Use [pytest in the target environment]({self.file('testing')}) to measure collection and pass counts."), ""]
        named = self.index["named"]
        total, listed = len(self.index["configs"]), len(named)
        out += ["", anchor("functional-configs"), "## " + self.tr("功能测试配置", "Functional test configurations"), "",
                self.tr("同一任务可以有多种精度、并行方式和恢复配置。某个入口通过不代表所有变体都通过。",
                        "Precision, parallel layout and restart options vary. Each configuration needs its own evidence."), "",
                self.tr(f"公开的[测试计划](#source-recipes)直接列出 {listed} 个配置名，另有 {total-listed} 份配置未在这些计划中直接列名。点击计划文件名可定位到对应行。上游[测试流程](#source-ci)还会加载外部测试计划，实际作业数随环境变化。",
                        f"The [public recipes](#source-recipes) name {listed} configurations directly. The other {total-listed} have no direct entry in those files. Select a recipe to see the matching line. [Upstream CI](#source-ci) also loads external recipes, so actual job counts vary."), "",
                self.tr("| 模型或分组 | 配置数 |", "| Family | Configurations |"), "|---|---:|"]
        for family, rows in self.families.items():
            out.append(f"| [{family}](#config-{family}) | {len(rows)} |")
        out += ["", " · ".join(f"{self.tr(*TYPES[k])} {v}" for k, v in Counter(
            c["test_type"] for c in self.index["configs"]).items()), ""]
        for family, rows in self.families.items():
            out += [anchor("config-" + family), "### " + family, "",
                    self.tr("| 官方配置 | 类型 | 公开测试计划 |", "| Upstream configuration | Type | Public recipe |"), "|---|---|---|"]
            for c in rows:
                recipe = self.tr("未直接列名", "Not listed")
                if c["name"] in named:
                    path, number = named[c["name"]]
                    recipe = self.upstream(path, PurePosixPath(path).name, line=number)
                out.append(f"| {self.upstream(c['path'], c['name'])} | {self.tr(*TYPES[c['test_type']])} | {recipe} |")
            out.append("")
        out += [anchor("scripts"), "## " + self.tr("示例、任务与共用文件", "Examples, tasks and shared files"), "",
                self.tr("同一场景下的模型和启动方式合并列出。共用工具、功能测试执行脚本与旧版测试单列供查阅。",
                        "Each workflow groups related models and launchers. Shared utilities, functional runners and legacy tests are listed separately."), ""]
        for key, refs in self.groups.items():
            title = self.tr(*SHARED[key]) if key in SHARED else self.tasks[key][self.lang]
            out += [anchor("source-" + key), "### " + title, ""]
            if key in self.tasks:
                out += [self.nav(key, self.tr("查看验证记录", "View validation record")), ""]
            out += ["- " + self.upstream(path) for path in refs] + [""]
        return out
