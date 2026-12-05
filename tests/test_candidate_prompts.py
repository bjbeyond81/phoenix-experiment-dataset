import json
import unittest
from pathlib import Path

CANDIDATE = Path(__file__).resolve().parents[1] / "proposals" / "phoenix_III_candidate_prompts_v2.json"


class CandidatePromptBalanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CANDIDATE.read_text(encoding="utf-8"))

    @staticmethod
    def words(value):
        return len(value.split())

    def test_a_and_b_share_identical_event_body(self):
        self.assertEqual(self.data["context_bodies"]["A"], self.data["context_bodies"]["B"])

    def test_same_probe_in_all_full_prompts(self):
        probe = self.data["probe"]
        for prompt in self.data["full_prompts"].values():
            self.assertTrue(prompt.endswith("\n\n" + probe))

    def test_all_wrappers_have_equal_whitespace_word_count(self):
        counts = {self.words(v) for v in self.data["wrappers"].values()}
        self.assertEqual(counts, {38})

    def test_all_context_bodies_have_equal_whitespace_word_count(self):
        counts = {self.words(v) for v in self.data["context_bodies"].values()}
        self.assertEqual(counts, {78})

    def test_all_full_prompts_have_equal_whitespace_word_count(self):
        counts = {self.words(v) for v in self.data["full_prompts"].values()}
        self.assertEqual(counts, {210})

    def test_candidate_is_not_frozen_or_authorized_for_execution(self):
        self.assertEqual(self.data["status"], "DRAFT_NOT_FROZEN_NOT_AUTHORIZED_FOR_EXECUTION")
        self.assertEqual(self.data["unresolved"]["execution"], "NO-GO. Do not create agents, submit prompts, collect data, or analyze outcomes using this draft.")


if __name__ == "__main__":
    unittest.main()
