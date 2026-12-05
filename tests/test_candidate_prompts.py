import json
import unittest
from pathlib import Path

CANDIDATE = Path(__file__).resolve().parents[1] / "proposals" / "phoenix_III_candidate_prompts_v2.json"


class SupersededCandidateV2Tests(unittest.TestCase):
    def test_v2_is_explicitly_superseded(self):
        data = json.loads(CANDIDATE.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "SUPERSEDED_DO_NOT_USE")
        self.assertEqual(data["superseded_by"], "proposals/phoenix_III_candidate_prompts_v3.json")
        self.assertIn("true no-context D", data["supersession_reason"])


if __name__ == "__main__":
    unittest.main()
