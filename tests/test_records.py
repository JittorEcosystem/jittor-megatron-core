"""Reject stale sources and accidental promotion of candidate-only validation."""
import importlib.util,json,shutil,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/"tools"/(name+".py"));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

class Records(unittest.TestCase):
    def test_original_upstream_bytes(self):self.assertGreater(module("upstream_inventory").check(),300)
    def test_fixed_parent_counts_and_child_counts(self):
        tasks,scope,data=module("support_matrix").load()
        self.assertEqual(len(tasks),19);self.assertEqual(len(scope["unit_subtasks"]),109)
        self.assertEqual(len(data["unit_subtask_results"]),218)
        self.assertEqual(sum(r["status"]=="fully_verified_candidate" for r in data["results"]),16)
    def test_generated_pages_are_current(self):
        for path,text in module("support_matrix").pages().items():self.assertEqual((ROOT/path).read_text(),text,path)
    def test_candidate_results_cannot_be_counted_twice(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp);shutil.copytree(ROOT/"support",tmp/"support")
            p=tmp/"support/results.json";d=json.loads(p.read_text());d["candidate_summary"]["cuda"]["fully_verified_candidate"]=9;p.write_text(json.dumps(d))
            m=module("support_matrix");m.ROOT=tmp
            with self.assertRaises(AssertionError):m.load()
    def test_candidate_evidence_cannot_promote_published_pin(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp);shutil.copytree(ROOT/"support",tmp/"support")
            p=tmp/"support/scope.json";d=json.loads(p.read_text());d["tasks"][0]["published_pin"]["cuda"]="verified";p.write_text(json.dumps(d))
            m=module("support_matrix");m.ROOT=tmp
            with self.assertRaises(AssertionError):m.load()
    def test_official_and_local_model_tables_are_separate(self):
        text=(ROOT/"docs/support.md").read_text();first,second=text.split("## Core API",1)
        self.assertIn("官方单测",first);self.assertNotIn("task-M001",first);self.assertIn("task-M001",second)
    def test_bilingual_document_pairs(self):
        names={p.name for p in (ROOT/"docs").glob("*.md")}
        for name in names:
            other=name.replace(".en.md",".md") if name.endswith(".en.md") else name[:-3]+".en.md"
            self.assertIn(other,names)
    def test_outputs_must_be_external(self):
        m=module("run_upstream_tests")
        with self.assertRaises(ValueError):m.external_output(ROOT/"outputs")

if __name__=="__main__":unittest.main()
