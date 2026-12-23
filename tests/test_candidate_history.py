"""The historical ledger must never grant release acceptance."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import support_matrix as matrix


class CandidateHistory(unittest.TestCase):
    def setUp(self):
        self.data = matrix.read("support/results.json")
        self.history = matrix.read(self.data["candidate_history"]["path"])

    def test_counts_distinguish_reports_from_reviewed_modules(self):
        _, _, data = matrix.load()
        for backend, totals in (("cuda", (84, 84, 0)), ("ascend", (81, 81, 0))):
            device = self.history["devices"][backend]
            count = data["unit_subtask_summary"][backend]["fully_verified_candidate"]
            self.assertEqual((len(device["reported_ids"]), count, len(device["pending_evidence"])), totals)
            self.assertEqual(data["candidate_summary"][backend]["fully_verified_candidate"], 0)
        self.assertTrue(all(row["status"] == "unverified" for row in data["results"]))
        self.assertEqual(data["published_pin_status"], "unverified")

    def test_eight_rank_receipts_and_exceptions(self):
        batch = matrix.read("support/evidence/official-modules-20261223.json")["reviews"]["cuda"]
        recent = self.history["cuda_followup"]
        self.assertEqual(len(recent["timeouts"]), 5)
        self.assertEqual(len(recent["completed"]), 6)
        self.assertEqual(sum(batch[t]["collected_cases"] for t in recent["completed"]), 117)
        self.assertTrue(all(batch[t]["rank_count"] == 16 for t in recent["completed"]))
        self.assertEqual(batch["U028"]["required_cases_passed"], 68)
        self.assertEqual(len(set(batch["U028"]["invalid_combinations"])), 4)
        self.assertEqual(batch["U064"]["expected_value_errors"], 2)
        self.assertEqual(batch["U064"]["positive_passed"], 1)
        for tid in ("U059", "U105"):
            row = batch[tid]
            self.assertEqual(row["functional_cases"] + row["empty_placeholders"], row["collected_cases"])

    def test_ascend_references_and_training_records(self):
        rows = matrix.read("support/evidence/official-modules-20261223.json")["reviews"]["ascend"]
        ascend = [row for row in self.data["unit_subtask_results"]
                  if row["backend"] == "ascend" and row["status"] == "fully_verified_candidate"]
        self.assertEqual(sum(row["reference"] == "torch_cuda" for row in ascend), 36)
        self.assertEqual({k for k, v in rows.items() if v["reference"] == "torch_cpu"}, {"U005", "U064"})
        paired = [v for v in rows.values() if v["reference"] == "torch_npu"]
        self.assertEqual(len(paired), 43)
        self.assertEqual(sum(row["rank_count"] for row in paired), 412)
        self.assertEqual(rows["U028"]["required_cases_passed"], 68)
        self.assertEqual(rows["U064"]["expected_value_errors"], 2)
        short = self.history["short_training"]["ascend"]
        self.assertEqual(len(short["tasks"]), 10)
        self.assertEqual(sum(v["file_count"] for v in short["tasks"].values()), 1008)

    def test_rejected_changes(self):
        original = matrix.read
        for change in ("overlap", "partial_ranks", "promote_training", "wrong_device", "wrong_manifest",
                       "no_paired_ranks", "wrong_host", "wrong_reference", "missing_resume"):
            # Recompute the pointer digest for history mutations to test the validation logic.
            history = original(self.data["candidate_history"]["path"])
            if change == "overlap":
                history["devices"]["ascend"]["pending_evidence"]["U002"] = {}
            elif change == "promote_training":
                history["short_training"]["full_protocol"] = True
            elif change == "missing_resume":
                history["short_training"]["ascend"]["tasks"]["T001"]["torch"]["loss"].pop()

            def edited(path):
                result = original(path)
                if path == "support/results.json":
                    result["candidate_history"] = {"path": str(snapshot), "sha256": sha}
                if path == "support/evidence/official-modules-20261223.json":
                    rows = result["reviews"]
                    if change == "no_paired_ranks":
                        del rows["ascend"]["U008"]["rank_count"]
                    elif change == "wrong_host":
                        rows["ascend"]["U064"]["scope"] = "device"
                    elif change == "wrong_reference":
                        rows["ascend"]["U007"]["reference"] = "torch_cuda"
                    elif change == "partial_ranks":
                        rows["cuda"]["U013"]["rank_count"] -= 1
                    elif change == "wrong_device":
                        rows["ascend"]["U019"]["reference"] = "torch_ascend"
                    elif change == "wrong_manifest":
                        rows["cuda"]["U013"]["candidate_source_manifest_sha256"] = "0" * 64
                return result

            with tempfile.TemporaryDirectory() as folder:
                snapshot = Path(folder) / "history.json"
                snapshot.write_text(json.dumps(history), encoding="utf-8")
                sha = hashlib.sha256(snapshot.read_bytes()).hexdigest()
                with self.subTest(change=change), patch.object(matrix, "read", edited):
                    with self.assertRaises(AssertionError):
                        matrix.load()

    def test_reviewed_rows_and_short_runs_visible_in_both_languages(self):
        pages = matrix.pages()
        for ext, pending, short in ((".md", "待核回执原件", "候选源码短程训练"),
                                    (".en.md", "Receipt pending", "Short candidate training runs")):
            page = pages["docs/validation" + ext]
            self.assertNotIn(pending, page)
            self.assertIn("torch_npu", page)
            self.assertIn("PyTorch CPU", page)
            self.assertIn("### Ascend", page)
            self.assertIn("### CUDA", page)
            self.assertIn(short, page)
            self.assertIn("#short-training", pages["docs/support" + ext])
            self.assertIn("81/109", pages["docs/support" + ext])
            self.assertIn("84/109", pages["docs/support" + ext])
