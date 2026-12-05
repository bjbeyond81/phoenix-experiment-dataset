import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "scripts" / "validate_phoenix.py"
SPEC = importlib.util.spec_from_file_location("validate_phoenix", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class ValidatorSelfTests(unittest.TestCase):
    def test_pipe_split(self):
        self.assertEqual(VALIDATOR.split_pipe("a.jpg | b.jpg"), ["a.jpg", "b.jpg"])

    def test_sha256_known_vector(self):
        import hashlib
        self.assertEqual(
            hashlib.sha256(b"abc").hexdigest(),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_conditions_are_four_unique_levels(self):
        self.assertEqual(set(VALIDATOR.CONDITIONS), {"A", "B", "C", "D"})
        self.assertEqual(len(set(VALIDATOR.CONDITIONS)), 4)

    def test_seeded_rng_is_deterministic(self):
        import random
        a = random.Random(7)
        b = random.Random(7)
        self.assertEqual([a.random() for _ in range(5)], [b.random() for _ in range(5)])


if __name__ == "__main__":
    unittest.main()
