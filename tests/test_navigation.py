"""Check pinned upstream destinations, evidence links and documentation language."""
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from tools import support_matrix, upstream_inventory

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')


class Navigation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.info = upstream_inventory.inspect_sources()
        cls.tasks = support_matrix.read("support/tasks.json")
        cls.pages = {ROOT / path: text for path, text in support_matrix.pages().items()}
        cls.docs = {
            path: path.read_text(encoding="utf-8")
            for pattern in ("README*.md", "docs/*.md", "support/README*.md")
            for path in ROOT.glob(pattern)
        }

    def test_public_inventory_and_counting_units(self):
        n = self.info["counts"]
        self.assertEqual((n["unit"], n["modules"], n["definitions"]), (112, 109, 402))
        self.assertEqual((n["empty"], n["nested"]), (8, 4))
        self.assertEqual((n["functional"], n["pretrain"]), (193, 10))
        self.assertEqual((n["examples"], n["tasks"]), (116, 41))
        self.assertEqual(len(self.info["named"]), 144)
        self.assertEqual(len(self.tasks), 44)
        self.assertEqual(len(support_matrix.load()[0]), 11)

    def test_parameter_counts_before_environment_filters(self):
        estimated = self.info["estimates"]
        self.assertEqual(estimated.keys(), self.info["active"].keys())
        self.assertEqual(estimated["tests/unit_tests/test_model_configs.py"], (579, 579))
        self.assertEqual(estimated["tests/unit_tests/test_inference.py"], (7, 7))
        self.assertEqual([sum(items) for items in zip(*estimated.values())], [1599, 1625])
        changes = {Path(path).name: hi - lo for path, (lo, hi) in estimated.items() if lo != hi}
        self.assertEqual(changes, {"test_token_dispatcher.py": 14, "test_a2a_token_dispatcher.py": 12})

    def test_all_source_links_resolve_in_the_pinned_archive(self):
        lock = self.info["lock"]
        for suffix in (".md", ".en.md"):
            reached = set()
            for path, text in self.docs.items():
                if path.name.endswith(".en.md") != (suffix == ".en.md"):
                    continue
                for _, href in LINK.findall(text):
                    if not href.startswith(lock["repository"] + "/"):
                        continue
                    kind, commit, *tail = href[len(lock["repository"]) + 1:].split("/", 2)
                    self.assertEqual(commit, lock["commit"], href)
                    target = unquote(urlsplit(tail[0]).path) if tail else ""
                    if kind == "blob":
                        self.assertIn(target, self.info["files"])
                        reached.add(target)
                    else:
                        self.assertEqual(kind, "tree")
                        self.assertTrue(not target or any(
                            f.startswith(target + "/") for f in self.info["files"]), href)
            expected = {p for p in self.info["files"] if upstream_inventory.group_name(p)}
            expected.update(p for entries in self.info["groups"].values() for p in entries)
            self.assertFalse(expected - reached, expected - reached)

    def test_links_language_and_section_ids(self):
        for path, text in self.docs.items():
            english = path.name.endswith(".en.md")
            name = path.name.removesuffix(".en.md" if english else ".md")
            self.assertIn(f"[中文]({name}.md) · [English]({name}.en.md)", text)
            tags = ANCHOR.findall(text)
            self.assertEqual(len(tags), len(set(tags)), path)
            if english:
                self.assertNotRegex(text.replace("[中文]", ""), r"[\u4e00-\u9fff]", path)
                self.assertEqual(tags, ANCHOR.findall(self.docs[path.with_name(name + ".md")]))
            else:
                self.assertNotRegex(text, r"\| Task \||\[Support\]|\[Validation\]", path)
            for label, href in LINK.findall(text):
                link = urlsplit(href)
                if link.scheme:
                    self.assertEqual(link.scheme, "https")
                    continue
                target = (path.parent / unquote(link.path)).resolve() if link.path else path
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), (path, href))
                if target.suffix == ".md" and label not in ("中文", "English"):
                    self.assertEqual(english, target.name.endswith(".en.md"), (path, href))
                if link.fragment:
                    self.assertIn(link.fragment, ANCHOR.findall(self.docs[target]), (path, href))

    def test_workflows_and_recipes_have_specific_destinations(self):
        for suffix, lang in ((".md", "zh"), (".en.md", "en")):
            support = self.pages[ROOT / "docs" / ("support" + suffix)]
            rows = [LINK.findall(line) for line in support.splitlines() if line.startswith("| [")]
            self.assertEqual(len(rows), len(self.tasks))
            for task, row in zip(self.tasks.values(), rows):
                self.assertEqual(row[0][0], task[lang])
                expected = f"validation{suffix}#task-{task['catalog_id']}"
                self.assertEqual([url for _, url in row[1:]], [expected] * 3)
            sources = self.pages[ROOT / "docs" / ("sources" + suffix)]
            self.assertEqual(sources.count("/model_config.yaml)"), 193)
            self.assertEqual(sources.count(".yaml#L"), 144)
            for name, (path, number) in self.info["named"].items():
                self.assertIn(f"{path}#L{number})", sources, name)

    def test_device_links_show_the_same_result_as_the_detail_page(self):
        for suffix, ok, small, partial, host, failed, pending in (
            (".md", "已验证", "小模型", "部分验证", "仅主机验证", "未通过", "未验证"),
            (".en.md", "Verified", "Small model", "Partially verified", "Host only", "Failed", "Unverified"),
        ):
            support = self.pages[ROOT / "docs" / ("support" + suffix)]
            validation = self.pages[ROOT / "docs" / ("validation" + suffix)]
            rows = [line for line in support.splitlines() if line.startswith("| [")]
            cells = {}
            for task, line in zip(self.tasks.values(), rows):
                tid = task["catalog_id"]
                values = LINK.sub(r"\1", line).split(" | ")[1:]
                values[-1] = values[-1].removesuffix(" |")
                cells[tid] = values
                self.assertEqual(values[1], pending)
                section = validation.split(f'id="task-{tid}"')[1].split('<a id=')[0]
                self.assertIn("| " + " | ".join(values) + " |", section, tid)
            for chip, count in ((0, 86), (2, 81)):
                self.assertIn(f"{partial}<br>{count}/109", cells["U-ALL"][chip])
                for tid in [k for k in cells if k.startswith("T")] + ["E12", "E13"]:
                    self.assertIn(f"{ok}<br>{small}", cells[tid][chip])
                self.assertTrue(cells["E08"][chip].startswith(host))
                self.assertTrue(cells["E05"][chip].startswith(partial))
                self.assertEqual(cells["E20"][chip], pending)
            self.assertTrue(cells["E03"][0].startswith(failed))
            self.assertTrue(cells["E03"][2].startswith(ok))
            self.assertIn("official-workflows-20261230.json", validation)
            self.assertIn("320033", validation)
            self.assertIn("23897", validation)
            self.assertIn('id="release-acceptance"', validation)
            unit = next(line for line in validation.splitlines() if 'id="unit-U064"' in line)
            self.assertIn(host, unit)

    def test_unit_links_and_reference_scope(self):
        expected = {t["id"] for t in support_matrix.read("support/scope.json")["unit_subtasks"]}
        for suffix in (".md", ".en.md"):
            page = self.pages[ROOT / "docs" / ("validation" + suffix)]
            self.assertEqual({tag[5:] for tag in ANCHOR.findall(page) if tag.startswith("unit-")}, expected)
            self.assertIn("../support/evidence/official-ascend-modules-20261210.json", page)
            self.assertIn("PyTorch", page.partition('id="official-unit-modules"')[2].split("|---")[0])

    def test_collection_commands_set_rank_before_import(self):
        examples = []
        for suffix in (".md", ".en.md"):
            doc = self.docs[ROOT / "docs" / ("testing" + suffix)]
            commands = [line for line in doc.splitlines() if "pytest --collect-only" in line]
            self.assertEqual(len(commands), 2)
            for cmd in commands:
                self.assertTrue(cmd.startswith("WORLD_SIZE=1 RANK=0 LOCAL_RANK=0 python -m pytest"))
            self.assertTrue(commands[0].endswith("tests/unit_tests/test_model_configs.py"))
            self.assertTrue(commands[1].endswith("tests/unit_tests"))
            examples.append(commands)
        self.assertEqual(*examples)

    def test_unrelated_sources_and_modified_hashes_are_rejected(self):
        read = upstream_inventory.read
        for alter in ("source", "digest"):
            def changed(path):
                record = read(path)
                if path.name == "tasks.json" and alter == "source":
                    record["E01"]["source"] = record["E02"]["source"]
                if path.name == "source-index.json" and alter == "digest":
                    sources = record["groups"]["E01"]
                    sources[next(iter(sources))] = "0" * 64
                return record

            with patch.object(upstream_inventory, "read", changed), self.assertRaises(AssertionError):
                upstream_inventory.inspect_sources()
