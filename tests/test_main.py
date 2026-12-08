import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main


class TestLine(unittest.TestCase):
    def test_within_199_chars(self):
        self.assertLessEqual(len(main.LINE), 199)
        self.assertGreater(len(main.LINE), 0)

    def test_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_review_format_present(self):
        # R1 opens as a star-rated performance review.
        self.assertTrue(main.LINE.startswith("Two stars:"))

    def test_plant_voice_beats(self):
        # Thirst, overwatering, light, and the new leaf are all
        # plant-experienced; the punchline lands on the leaf.
        self.assertIn("nine days without water", main.LINE)
        self.assertIn("drowns me", main.LINE)
        self.assertIn("toward the sun", main.LINE)
        self.assertIn("my new leaf", main.LINE)
        self.assertTrue(main.LINE.endswith("believes him."))

    def test_validate_rejects_bad_lines(self):
        with self.assertRaises(ValueError):
            main.validate("")
        with self.assertRaises(ValueError):
            main.validate(" padded ")
        with self.assertRaises(ValueError):
            main.validate("two\nlines")
        with self.assertRaises(ValueError):
            main.validate("x" * 200)
        with self.assertRaises(ValueError):
            # A line that drops the plant beats flattens the voice.
            main.validate("He is a fine caretaker and I am content.")

    def test_deterministic_output_mode_644(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py"],
                    check=True,
                    env=env,
                    cwd=os.path.join(os.path.dirname(__file__), ".."),
                )
                path = os.path.join(tmp, "entry.txt")
                self.assertEqual(oct(os.stat(path).st_mode)[-3:], "644")
                outputs.append(open(path, "rb").read())
        self.assertEqual(outputs[0], outputs[1])
        self.assertTrue(outputs[0].endswith(b"\n"))
        self.assertEqual(
            outputs[0].decode("utf-8").rstrip("\n"), main.LINE
        )


if __name__ == "__main__":
    unittest.main()
