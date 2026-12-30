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


# Scopes describe the part of a workflow exercised by a candidate.
WORKFLOW_SCOPES = {
    "checkpoint": ("小模型训练与检查点", "Small model and checkpoint"),
    "generation": ("小模型生成", "Small-model generation"),
    "requests": ("小模型 · 进程内请求", "Small model · in-process requests"),
    "offline_llama": ("小模型 · 仅离线 Llama", "Small model · offline Llama only"),
    "preprocessing": ("小模型 · BERT 与 CPU FAISS", "Small model · BERT and CPU FAISS"),
    "host": ("主机脚本", "Host script"),
    "conversion": ("权重转换", "Weight conversion"),
    "compact_vlm": ("小模型合成输入", "Small model with synthetic inputs"),
    "host_scores": ("主机构造样本计分", "Host scoring on fixtures"),
    "synthetic_scores": ("合成样本计分", "Synthetic sample scoring"),
    "evaluation": ("小模型 · 小样本评估", "Small model · evaluation sample"),
    "short_tuning": ("小模型短程微调", "Small model · short fine-tuning"),
    "race": ("小模型 · 三组种子对照", "Small model · three seeds"),
    "retrieval": ("小模型 · 检索与 CPU FAISS", "Small model · retrieval with CPU FAISS"),
    "replay": ("小模型 · 批次回放对照", "Small model · batch replay"),
    "dialogue": ("小模型 · 构造对话样本", "Small model · dialogue fixtures"),
    "offline_gpt": ("离线小模型生成", "Small offline GPT run"),
    "compact_gpt": ("小模型 · 八卡续训", "Small model · eight-device resume"),
    "sft": ("小模型 · 2 步预热 + 6 步微调", "Small model · 2 warm-up + 6 fine-tuning steps"),
    "vlm_generation": ("小模型 · 单帧与双帧生成", "Small model · one- and two-frame generation"),
    "dynamic": ("小模型 · 替换注意力实现", "Small model · adapted attention"),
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
        self.history = index["history"]
        self.snapshot = data["candidate_history"]["path"]
        self.batch = index["followup"]
        self.receipts = data["candidate_followup"]["path"]
        self.latest = index["workflows"]
        self.latest_path = data["candidate_workflows"]["path"]
        self.workflows = {b: d["workflows"] | self.latest["devices"][b]["workflows"]
                          for b, d in self.batch["devices"].items()}
        self.groups = index["groups"]
        self.n = index["counts"]
        self.base = index["lock"]["repository"]
        self.commit = index["lock"]["commit"]
        self.counts = {b: s["fully_verified_candidate"] for b, s in data["unit_subtask_summary"].items()}
        self.families = defaultdict(list)
        for cfg in index["configs"]:
            self.families[cfg["family"]].append(cfg)
        self.verified = self.tr("已验证", "Verified")
        self.partial = self.tr("部分验证", "Partially verified")
        self.host_only = self.tr("仅主机验证", "Host only")
        self.unverified = self.tr("未验证", "Unverified")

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

    def result(self, tid, device):
        """Describe only the scope actually exercised on this candidate."""
        if device not in self.workflows:
            return self.unverified, ""
        if tid == "U-ALL":
            count, total = self.counts[device], self.n["modules"]
            return (self.verified if count == total else self.partial,
                    self.tr(f"{count}/{total} 个文件", f"{count}/{total} files"))
        if tid in self.baseline:
            checks = self.batch["continuity"]
            if any(tid in run["tasks"] for run in checks[device]):
                steps = f"{checks['checkpoint']}+{checks['resumed']}"
                return self.verified, self.tr(f"小模型 · {steps} 步续训", f"Small model · {steps} steps with resume")
        if tid in self.latest["devices"][device]["failures"]:
            return self.tr("未通过", "Failed"), self.tr("小模型 · 反序请求越界", "Small model · reverse order index error")
        entry = self.workflows[device].get(tid)
        if not entry:
            return self.unverified, ""
        scope = entry["scope"]
        note = self.tr(*WORKFLOW_SCOPES[scope])
        if scope in {"host", "host_scores"}:
            return self.host_only, note
        if scope in {"checkpoint", "generation", "preprocessing", "conversion", "compact_vlm",
                     "evaluation", "short_tuning", "race", "retrieval", "dialogue",
                     "sft", "vlm_generation", "dynamic"}:
            return self.verified, note
        return self.partial, note

    def cell(self, tid, device, link=False):
        label, note = self.result(tid, device)
        if link:
            label = self.nav(tid, label)
        return label + ("<br>" + note if note else "")

    def scope_note(self):
        return self.tr(
            "**已验证**指候选源码在所列配置下通过。小模型结果只覆盖标注的规模。**部分验证**表示仅覆盖部分流程，**仅主机验证**不计入设备通过。",
            "**Verified** means the candidate passed the listed configuration. Small-model checks cover only the stated scale. **Partially verified** covers part of a workflow. **Host only** does not count as a device pass.")

    def nav(self, tid, label):
        return f"[{label}]({self.file('validation')}#task-{tid})"

    def support(self):
        out = self.head("support", "功能与芯片支持", "Feature and hardware support")
        version = self.index["lock"]["version"]
        root = f"[Megatron Core {version}]({self.base}/tree/{self.commit})"
        out += [root + self.tr("。点击任务名查看 NVIDIA 原始代码，点击芯片状态查看验证范围。",
                               ". Select a task for the original NVIDIA source or a device status for the validation scope."), "",
                self.scope_note(), "",
                self.tr("[固定版本验收状态](validation.md#release-acceptance)单独列出。",
                        "[Pinned release acceptance](validation.en.md#release-acceptance) is tracked separately."), ""]
        modules, definitions = self.n["modules"], self.n["definitions"]
        configs, named = self.n["functional"], len(self.index["named"])
        src = self.file("sources")
        out += [self.tr(
            f"[{modules} 个单测文件]({src})共定义 {definitions} 个测试函数和方法，含 {self.n['empty']} 个空占位。另有 [{configs} 份功能测试配置]({src}#functional-configs)，其中 {named} 份在公开测试计划中直接列名。",
            f"[{modules} unit test files]({src}) define {definitions} test functions and methods, including {self.n['empty']} empty placeholders. Public recipes name {named} of the [{configs} functional test configurations]({src}#functional-configs)."), ""]
        out += [self.tr(
            f"[查看参数展开后的用例数及计算方法]({src}#expanded-items)",
            f"[How parameterized cases are counted]({src}#expanded-items)"), ""]
        validation = self.file("validation")
        out += [anchor("candidate-progress"), "## " + self.tr("候选源码验证进度", "Candidate validation progress"), ""]
        out += [self.tr(f"截至 {self.latest['as_of']}，下表按实测配置统计。单测文件数单独列出。",
                       f"Results as of {self.latest['as_of']} cover the listed configurations. Unit files are counted separately."), "",
                self.tr("| 设备 | 单测文件已核对 | 小模型预训练已验证 | 示例已验证 | 示例部分验证 | 仅主机验证 | 示例未通过 | 示例未验证 |",
                        "| Device | Unit files reviewed | Small-model pretraining verified | Workflows verified | Partial | Host only | Failed | Unverified |"),
                "|---|---:|---:|---:|---:|---:|---:|---:|"]
        workflows = self.tasks.keys() - self.baseline.keys()
        training = self.baseline.keys() - {"U-ALL"}
        for backend, device in (("cuda", "CUDA"), ("ascend", "Ascend")):
            counts = Counter(self.result(tid, backend)[0] for tid in workflows)
            trained = sum(self.result(tid, backend)[0] == self.verified for tid in training)
            reviewed = f"[{self.counts[backend]}/{modules}]({validation}#official-unit-modules)"
            out.append(f"| {device} | {reviewed} | {trained}/{len(training)} | {counts[self.verified]}/{len(workflows)} "
                       f"| {counts[self.partial]} | {counts[self.host_only]} | {counts[self.tr('未通过', 'Failed')]} | {counts[self.unverified]} |")
        out += ["", self.tr(
            f"CUDA [U021]({validation}#unit-U021) 分三组跑完 41 个用例，未计入整文件数。昇腾已核对文件中有 2 个只含主机断言。",
            f"CUDA [U021]({validation}#unit-U021) ran 41 cases in three groups and is excluded from whole-file counts. Two reviewed Ascend files cover only host assertions."), "",
            self.tr(
            f"两端各 10 个预训练入口均完成[小模型续训对照]({validation}#checkpoint-continuity)。另见[昇腾 GPT 与 RACE 数值对照]({validation}#ascend-numerics)和[早期短程记录]({validation}#short-training)。",
            f"Ten pretraining scripts on each platform completed [small-model resume checks]({validation}#checkpoint-continuity). See [Ascend GPT and RACE comparisons]({validation}#ascend-numerics) and [earlier short runs]({validation}#short-training)."), ""]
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
                cells = [self.cell(tid, chip, link=True) for chip in DEVICES]
                out.append("| " + " | ".join([link, *cells]) + " |")
            out.append("")
        return out

    def unit_cell(self, tid, backend):
        row = self.records[tid, backend]
        if row["status"] != "fully_verified_candidate":
            pending = self.history["devices"][backend]["pending_evidence"].get(tid)
            if pending:
                label = {
                    "snapshot": ("待补逐项回执", "Snapshot only"),
                    "ledger": ("待核回执原件", "Receipt pending"),
                    "manifest_pending": ("待核源码清单", "Manifest pending"),
                }[pending["level"]]
                return f"[{self.tr(*label)}](../{self.snapshot})"
            if backend == "cuda" and tid == self.batch["grouped"]["id"]:
                return self.tr(f"[分组 13+12+16，整文件超时](../{self.receipts})",
                               f"[Groups of 13+12+16, whole file timed out](../{self.receipts})")
            if backend == "ascend" and tid == "U048":
                return self.tr(f"[两框架各 3/6 通过](../{self.receipts})",
                               f"[3/6 passed in each runtime](../{self.receipts})")
            if backend == "cuda" and tid in self.history["cuda_followup"]["timeouts"]:
                return self.tr("运行超时", "Timed out")
            return self.tr("未收录", "No record")
        cases, world = row["collected_cases"], row["world_size"]
        en_cases = "case" if cases == 1 else "cases"
        en_ranks = "rank" if world == 1 else "ranks"
        label = self.host_only if row.get("reference") == "torch_cpu" else self.verified
        value = label + " · " + self.tr(f"{cases} 个用例，{world} 个进程", f"{cases} {en_cases}, {world} {en_ranks}")
        if backend == "ascend":
            reference = {"torch_cuda": "PyTorch CUDA", "torch_cpu": "PyTorch CPU",
                         "torch_npu": "torch_npu"}[row["reference"]]
            value += " · " + self.tr(f"参照 {reference}", f"Reference {reference}")
        details = {
            "U028": ("68 个适用用例通过，4 个无效组合", "68 applicable passes, 4 invalid combinations"),
            "U064": ("含 2 个符合预期的异常", "Includes 2 expected exceptions"),
            "U059": ("含 4 个空占位", "Includes 4 empty placeholders"),
            "U105": ("含 1 个空占位", "Includes 1 empty placeholder"),
        }
        if tid in details:
            value += " · " + self.tr(*details[tid])
        links = [f"[{self.tr('记录','Review')}](../{e['path']})" for e in row["evidence"]]
        links.append(f"[{self.tr('源码清单','Manifest')}](../{row['source_manifest']['path']})")
        return value + " · " + " · ".join(links)

    def training_summary(self):
        short = self.history["short_training"]
        out = [anchor("short-training"), "## " + self.tr("候选源码短程训练", "Short candidate training runs"), "",
               self.tr("CUDA 和昇腾均在单卡上使用 FP16 小模型训练 2 步，再从检查点续训 1 步。下表列出续训后的损失和更新过的参数张量数。各次运行初始化不同，损失不能直接用于判断数值一致性。",
                       "Each backend used one device and small FP16 models for two training steps and one resumed step. The tables show final loss and updated parameter tensor counts. Initialization differed across runs, so losses cannot establish numerical parity."), "",
               self.tr("短程记录单独统计。完整验收要求训练 50 步、续训 5 步并进行数值对照。",
                       "Short runs are tracked separately. Full acceptance requires 50 training steps, five resumed steps and a numerical comparison."), ""]
        for backend, label in (("cuda", "CUDA"), ("ascend", "Ascend")):
            out += [f"### {label}", "",
                    self.tr("| 官方入口 | PyTorch 损失 | Jittor 损失 | 更新张量数（PyTorch / Jittor） |",
                            "| Script | PyTorch loss | Jittor loss | Updated tensors (PyTorch / Jittor) |"),
                    "|---|---:|---:|---:|"]
            for tid, entry in short[backend]["tasks"].items():
                torch, jittor = entry["torch"], entry["jittor"]
                title = self.tasks[tid][self.lang]
                out.append(f"| [{title}](#task-{tid}) | {torch['loss'][-1]:.6g} | {jittor['loss'][-1]:.6g} | "
                           f"{torch['updated_parameters']} / {jittor['updated_parameters']} |")
            out.append("")
        out += [self.tr(
            "Mamba 行统计低精度模型参数的变化。另查优化器的 FP32 主参数，两种设备上两个框架均有 12 个张量更新。",
            "The Mamba row counts changes in low-precision model tensors. All 12 FP32 master tensors changed in both runtimes on both devices."), "",
            self.tr(f"[查看短程运行数据和回执摘要](../{self.snapshot})",
                            f"[Short run data and receipt digests](../{self.snapshot})"), ""]
        return out

    def followup_summary(self):
        trial = self.batch["continuity"]
        out = [anchor("checkpoint-continuity"), "## " + self.tr("小模型检查点续训", "Small-model checkpoint continuity"), "",
               self.tr(f"[查看各入口回执摘要及候选源码哈希](../{self.receipts})",
                       f"[Receipts and candidate source hashes by entry point](../{self.receipts})"), "",
               self.tr("在每个框架内，分别比较连续训练 55 步与从第 50 步检查点恢复后再训练 5 步的结果。每轮 10 个入口的模型张量、优化器张量逐项相同，最后 5 步的损失在日志精度下一致。Jittor 回退为零。使用小模型和构造样本，未按原规模验收，也未逐项比较两个框架的全部训练状态。",
                       "Each runtime compared 55 continuous steps with five more steps after restoring step 50. For all ten entries per trial, model and optimizer tensors matched exactly and the last five losses matched at log precision. Jittor recorded zero fallbacks. These small synthetic runs cover neither full-size acceptance nor every training state across runtimes."), "",
               self.tr("| 设备 | 作业 | 每个框架的入口数 | 模型张量 | 优化器张量 |",
                       "| Device | Jobs | Entries per runtime | Model tensors | Optimizer tensors |"),
               "|---|---|---:|---:|---:|"]
        for backend in self.workflows:
            for run in trial[backend]:
                jobs = ", ".join(map(str, run["jobs"]))
                tasks = run["tasks"].values()
                model = sum(t["model"] for t in tasks)
                optimizer = sum(t["optimizer"] for t in tasks)
                out.append(f"| {DEVICES[backend]} | {jobs} | {len(tasks)} | {model} | {optimizer} |")
        out += ["", self.tr(
            "昇腾 ICT 使用 23251 重跑的两端结果。另在八卡上检查 BERT 和 T5 的恢复状态，各框架 8 个进程全部一致。T5 的 Jittor 进程启用了 HCCL 确定性计算。",
            "Ascend ICT uses both runtimes from retry 23251. Separate BERT and T5 restore checks matched on all eight ranks in each runtime. Jittor used deterministic HCCL for T5."), "",
            self.tr("CUDA 两轮独立启动之间，Jittor Mamba 的末五步损失最大差为 0.000018。另在 RTX 4090 上为该形状固定一个 Triton 反向内核配置，三个独立进程的模型、优化器和日志损失在各框架内均可复现。",
                    "Across two independent CUDA trials, Jittor Mamba logged a maximum loss difference of 0.000018 over the last five steps. In a separate RTX 4090 check, fixing one Triton backward kernel configuration for the tested shape in Jittor gave reproducible model, optimizer and logged losses within each runtime over three launches."), "",
            anchor("ascend-numerics"), "## " + self.tr("昇腾跨框架数值对照", "Cross-runtime numerical comparisons on Ascend"), ""]
        moe = self.batch["ascend_checks"]["T002"]
        race = self.batch["ascend_checks"]["D03"]
        out += [self.tr(
            f"- [GPT 四专家模型](#task-T002)在八卡上训练 {moe['steps']} 步。保留 PyTorch 默认 AdamW 和范数计算，调整 Jittor 候选的 FP32 更新及范数归约顺序。两轮各有 {moe['rank_route_entries']:,} 条按进程统计的专家选择记录，差异由原先的 {moe['baseline_route_mismatches']:,} 条降至零。训练和评估损失一致。第二轮逐步核对梯度、参数摘要各 {moe['second_run_grad_digests']} 份，并在第 1、2、3、5、50 步逐元素抽查。未逐步核对优化器内部状态。",
            f"- [Four-expert GPT](#task-T002) ran for {moe['steps']} steps on eight devices. PyTorch retained its default AdamW and norms. Adjusting the order of FP32 updates and norm reductions in the Jittor candidate reduced routing mismatches from {moe['baseline_route_mismatches']:,} to zero across {moe['rank_route_entries']:,} rank-level decisions in each of two trials. Training and evaluation losses matched. The second trial compared {moe['second_run_grad_digests']} gradient and parameter digests each, sampling elements at steps 1, 2, 3, 5 and 50. Optimizer internals were not checked at every step."),
            self.tr(
            f"- [RACE](#task-D03) 适配旧接口并启用确定性计算。两轮各用三个种子，每个种子训练 {race['steps_per_seed']} 步。每轮的 {race['gradients']} 份梯度、{race['parameters']} 份更新后参数、{race['loss_records']} 条损失和 {race['question_scores']} 道合成题的选项分数均一致。未测真实语料准确率。",
            f"- [RACE](#task-D03) used adapted legacy interfaces and deterministic execution. Two trials ran three seeds for {race['steps_per_seed']} steps each. Each trial matched {race['gradients']} gradients, {race['parameters']} updated parameters, {race['loss_records']} losses and option scores for {race['question_scores']} synthetic questions. Real-data accuracy was not measured."), "",
            self.tr("两项均使用构造输入和候选实现，Jittor 回退为零。另有 [U048](#unit-U048) 在两个框架上均未通过，涉及精确浮点断言和首步生成结束符。",
                    "Both comparisons used synthetic inputs and candidate implementations with zero Jittor fallbacks. Separately, [U048](#unit-U048) failed on both runtimes due to an exact floating-point assertion and first-step end tokens."), ""]
        return out

    def workflow_summary(self):
        out = [anchor("workflow-runs"), "## " + self.tr("新增实测", "Latest runs") + f" · {self.latest['as_of']}", "",
               self.tr(f"[运行记录与源码哈希](../{self.latest_path})。通过的配置均对照 PyTorch，Jittor 回退为零。下列误差为最大绝对误差。",
                       f"[Run records and source hashes](../{self.latest_path}). Successful runs were compared with PyTorch and had zero Jittor fallbacks. Errors are maximum absolute differences."), ""]
        notes = {
            "E12": ("单卡小模型 Mistral/CLIP，使用合成输入和适配后的训练入口。投影层预热 2 步后恢复检查点，再微调 6 步。每步更新 12 个张量，重载 29 个张量后复测损失一致。",
                    "Single-device small Mistral/CLIP with synthetic inputs and an adapted training driver. After two projector warm-up steps, training resumed from a checkpoint for six fine-tuning steps. Twelve tensors changed each step. Loss matched after reloading all 29 tensors."),
            "E13": ("小模型 Mistral/CLIP 使用随机权重。单帧和双帧合成输入各两条，逐个对照生成的词元和分数。使用本地层配置及输入或采样适配，未评估真实数据集精度。",
                    "Small Mistral/CLIP with random weights. Tokens and logits were compared on two single-frame and two double-frame synthetic samples using local layers and input or sampling adapters. No dataset accuracy was measured."),
            "E03": ("小模型 GPT 使用同一检查点，检查正序、反序、重复请求。昇腾两端均按请求用矩阵乘法和 softmax 替代 CUDA 专用注意力，并适配请求长度和缓存重排。",
                    "Small GPT with the same checkpoint and normal, reversed and repeated requests. On Ascend both runtimes used per-request matrix multiplication and softmax in place of CUDA-specific attention, with adaptations for request length and cache reordering."),
        }
        for tid, note in notes.items():
            out += [anchor("run-" + tid), f"### [{tid} · {self.tasks[tid][self.lang]}](#task-{tid})", "",
                    self.tr(*note), ""]
            for backend, device in self.latest["devices"].items():
                name = DEVICES[backend]
                if tid in device["failures"]:
                    failed = device["failures"][tid]
                    reason = self.tr("未通过。正序一致，反序时 Jittor 访问长度为 2 的维度上的索引 2。", failed["reason"])
                    out.append(f"- **{name}** ({failed['job']}) · {reason}")
                    continue
                for r in device["workflows"][tid]["runs"]:
                    if tid == "E12":
                        metrics = self.tr("损失、梯度、权重误差分别为 ", "Loss, gradient and weight errors were ")
                        metrics += " / ".join(f"{r[k]:.3g}" for k in ("sft_max_loss_error", "sft_max_grad_error", "sft_max_weight_error"))
                    else:
                        variant = {"mcore": "MCore · ", "legacy": "Legacy · ", None: ""}[r.get("variant")]
                        n, error = r["matched_tokens"], r["max_logits_error"]
                        metrics = variant + self.tr(f"{n} 个词元全部一致，输出分数误差 {error:.3g}",
                                                    f"All {n} tokens matched, logit error {error:.3g}")
                    out.append(f"- **{name}** ({r['job']}) · {metrics}")
            out.append("")
        return out

    def validation(self):
        out = self.head("validation", "验证记录", "Validation records")
        out += [self.scope_note(), "",
                self.tr("[按设备查看全部任务](support.md) · [本轮新增实测](#workflow-runs)",
                        "[Browse tasks by device](support.en.md) · [Latest runs](#workflow-runs)"), ""]
        out += [self.tr(
            "查看[验收标准](testing.md)、[原始验收配置](../support/scope.json)与[已收录证据清单](../support/results.json)。",
            "See [acceptance criteria](testing.en.md), [original specifications](../support/scope.json) and [recorded evidence](../support/results.json)."), ""]
        out += [self.tr(
            "[直接查看候选源码的单测明细](#official-unit-modules)",
            "[Jump to candidate unit test records](#official-unit-modules)"), ""]
        out += self.workflow_summary()
        out += self.followup_summary()
        out += self.training_summary()
        out += [anchor("release-acceptance"), "## " + self.tr("固定版本验收", "Pinned release acceptance"), "",
                self.tr("固定版本的单测套件和 10 个预训练入口尚未完成原规模验收。下表按候选源码的实际配置记录验证结果。",
                        "The pinned release awaits full-scale acceptance for the unit suite and ten pretraining scripts. The tables below report the configurations tested on candidate builds."), ""]
        for tid, task in self.tasks.items():
            path = self.official(tid)
            src = self.upstream(path, directory=tid == "U-ALL")
            out += [anchor("task-" + tid), f"## {tid} · {task[self.lang]}", "", src, ""]
            if tid == "U-ALL":
                out += [self.tr(f"全部 {self.n['modules']} 个模块的必测用例通过后，才计为套件通过。[查看候选源码逐文件结果](#official-unit-modules)。",
                                f"Acceptance requires all mandatory cases in {self.n['modules']} modules. [Candidate results by file](#official-unit-modules)."), ""]
            elif tid in self.baseline:
                out += [self.tr("[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)",
                                "[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)"), ""]
                if tid == "T002":
                    out += [self.tr("[昇腾八卡数值对照](#ascend-numerics)",
                                    "[Eight-device Ascend comparison](#ascend-numerics)"), ""]
                p = self.baseline[tid]["protocol"]
                steps, resume = p["training_steps"], p["continuation_steps"]
                out += [self.tr(f"原规模验收要求按官方配置训练 {steps} 步，至少评估一次，保存检查点后用新进程续训 {resume} 步。与原生 PyTorch 对照损失、参数更新及恢复结果。",
                                f"For full-scale acceptance, train for {steps} steps, evaluate at least once, save a checkpoint and resume for {resume} steps in a new process. Compare loss, updates and restored state against native PyTorch."), ""]
            elif any(tid in d["workflows"] or tid in d["failures"] for d in self.latest["devices"].values()):
                out += [self.tr(f"[实测结果与运行条件](#run-{tid})", f"[Run results and conditions](#run-{tid})"), ""]
            else:
                scopes = []
                for chip, entries in self.workflows.items():
                    if tid in entries:
                        entry = entries[tid]
                        label = self.result(tid, chip)[1]
                        job = f" ({entry['job_id']})" if "job_id" in entry else ""
                        scopes.append(f"{DEVICES[chip]} · {label}{job}")
                if scopes:
                    out += [self.tr(f"[候选记录](../{self.receipts})", f"[Candidate records](../{self.receipts})")
                            + " · " + " / ".join(scopes), ""]
                    if tid == "D03":
                        out += [self.tr("[昇腾三组种子数值对照](#ascend-numerics)",
                                        "[Three-seed Ascend comparison](#ascend-numerics)"), ""]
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
                    "| " + " | ".join(self.cell(tid, d) for d in DEVICES) + " |", ""]
        refs = Counter(r["reference"] for (tid, chip), r in self.records.items()
                       if chip == "ascend" and r["status"] == "fully_verified_candidate")
        out += [anchor("official-unit-modules"), "## " + self.tr("候选源码单测明细", "Candidate unit test records"), "",
                self.tr(f"候选源码按官方文件统计。CUDA 已核对 {self.counts['cuda']} 个，昇腾已核对 {self.counts['ascend']} 个。标为待补或待核的文件仅来自[历史台账](../{self.snapshot})，不计入已核对数。仅在主机执行的断言只覆盖主机行为。",
                        f"Reviewed candidate files total {self.counts['cuda']} on CUDA and {self.counts['ascend']} on Ascend. Pending files are listed in the [historical ledger](../{self.snapshot}) and excluded from reviewed counts. Host-only assertions retain host scope."), "",
                self.tr(
                    f"昇腾已核对文件中，{refs['torch_npu']} 个与同设备的 torch_npu 逐进程核对用例及结果，{refs['torch_cuda']} 个参照 PyTorch CUDA 用例，{refs['torch_cpu']} 个参照 PyTorch CPU 主机端断言。见[首批记录](../support/evidence/official-ascend-modules-20261210.json)和[补充记录](../support/evidence/official-modules-20261223.json)。",
                    f"Ascend references include {refs['torch_npu']} files with matching cases and outcomes per rank on torch_npu, {refs['torch_cuda']} with PyTorch CUDA cases and {refs['torch_cpu']} with PyTorch CPU host assertions. See the [initial records](../support/evidence/official-ascend-modules-20261210.json) and [supplement](../support/evidence/official-modules-20261223.json)."), "",
                self.tr("候选版本包含兼容性修复，部分测试使用非融合层，不代表原生 Transformer Engine 内核覆盖。各条记录的 Jittor 回退数为零。U028 排除上游明确无效的组合，U064 核对预期异常。空占位只计收集数。",
                        "Candidates include compatibility changes and some tests use unfused layers. Native Transformer Engine kernel coverage is unverified. Reviewed records show zero Jittor fallbacks. U028 excludes invalid upstream combinations. U064 checks expected exceptions. Empty placeholders count only toward collection."), "",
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
