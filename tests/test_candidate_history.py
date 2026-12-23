"""The historical ledger must never grant release acceptance."""
import unittest
from unittest.mock import patch

from tools import support_matrix as matrix


class CandidateHistory(unittest.TestCase):
    def setUp(self):
        self.data = matrix.read("support/results.json")
        self.history = matrix.read(self.data["candidate_history"]["path"])

    def test_counts_distinguish_reports_from_reviewed_modules(self):
        _, _, data = matrix.load()
        for backend, totals in (("cuda", (84, 84, 0)), ("ascend", (81, 23, 58))):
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

    def test_rejected_changes(self):
        original = matrix.read
        for change in ("overlap", "partial_ranks", "promote_training", "wrong_device", "wrong_manifest"):
            def edited(path):
                result = original(path)
                if path == self.data["candidate_history"]["path"]:
                    if change == "overlap":
                        result["devices"]["ascend"]["pending_evidence"]["U002"] = {}
                    elif change == "promote_training":
                        result["short_training"]["full_protocol"] = True
                if path == "support/evidence/official-modules-20261223.json":
                    rows = result["reviews"]
                    if change == "partial_ranks":
                        rows["cuda"]["U013"]["rank_count"] -= 1
                    elif change == "wrong_device":
                        rows["ascend"]["U019"]["reference"] = "torch_ascend"
                    elif change == "wrong_manifest":
                        rows["cuda"]["U013"]["candidate_source_manifest_sha256"] = "0" * 64
                return result

            with self.subTest(change=change), patch.object(matrix, "read", edited):
                with self.assertRaises(AssertionError):
                    matrix.load()

    def test_unreviewed_rows_and_short_runs_visible_in_both_languages(self):
        pages = matrix.pages()
        for ext, pending, short in ((".md", "待核回执原件", "候选源码短程训练"),
                                    (".en.md", "Receipt pending", "Short candidate training runs")):
            page = pages["docs/validation" + ext]
            self.assertIn(pending, page)
            self.assertIn(short, page)
            self.assertIn("#short-training", pages["docs/support" + ext])
            self.assertIn("81/109", pages["docs/support" + ext])
            self.assertIn("84/109", pages["docs/support" + ext])
