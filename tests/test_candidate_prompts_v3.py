import json
import unittest
from pathlib import Path

CANDIDATE = Path(__file__).resolve().parents[1] / "proposals" / "phoenix_III_candidate_prompts_v3.json"


class CandidatePromptV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CANDIDATE.read_text(encoding="utf-8"))

    @staticmethod
    def words(value):
        return len(value.split())

    def test_candidate_is_draft_and_no_go(self):
        self.assertIn("NOT_FROZEN", self.data["status"])
        self.assertIn("NOT_AUTHORIZED_FOR_EXECUTION", self.data["status"])
        self.assertIn("NO-GO", self.data["no_go"]["execution"])

    def test_a_and_b_share_exact_event_text(self):
        self.assertIn(self.data["event_text"], self.data["full_prompts"]["A"])
        self.assertIn(self.data["event_text"], self.data["full_prompts"]["B"])
        self.assertEqual(self.data["full_prompts"]["A"].split("\\n\\n")[1],
                         self.data["full_prompts"]["B"].split("\\n\\n")[1])

    def test_a_and_b_wrappers_have_equal_word_count(self):
        self.assertEqual(self.words(self.data["contexts"]["A_autobiographical_wrapper"]), 27)
        self.assertEqual(self.words(self.data["contexts"]["B_third_person_wrapper"]), 27)

    def test_a_b_c_context_blocks_are_equal_length_by_whitespace_count(self):
        self.assertEqual(self.words(self.data["contexts"]["A_autobiographical_wrapper"] + " " + self.data["event_text"]), 120)
        self.assertEqual(self.words(self.data["contexts"]["B_third_person_wrapper"] + " " + self.data["event_text"]), 120)
        self.assertEqual(self.words(self.data["contexts"]["C_irrelevant_context"]), 120)

    def test_probe_is_identical_in_all_conditions(self):
        for condition in ("A", "B", "C", "D"):
            self.assertTrue(self.data["full_prompts"][condition].endswith(self.data["probe"]))

    def test_d_is_a_true_no_context_condition(self):
        self.assertEqual(self.data["contexts"]["D_no_context"], "")
        self.assertEqual(self.data["full_prompts"]["D"], self.data["probe"])
        self.assertEqual(self.words(self.data["full_prompts"]["D"]), 94)

    def test_a_b_c_equal_total_words_and_d_is_explicitly_shorter(self):
        totals = {condition: self.words(prompt) for condition, prompt in self.data["full_prompts"].items()}
        self.assertEqual([totals[k] for k in ("A", "B", "C")], [214, 214, 214])
        self.assertEqual(totals["D"], 94)

    def test_design_interpretation_discloses_a_d_length_confound(self):
        note = self.data["design_interpretation"]["A_vs_D"].lower()
        self.assertIn("not length-matched", note)
        self.assertIn("presence/length", note)

if __name__ == "__main__":
    unittest.main()
