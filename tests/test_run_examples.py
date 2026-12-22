import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_examples.py"
spec = importlib.util.spec_from_file_location("run_examples", SCRIPT)
run_examples = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run_examples)

DESCRIPTION = "<p>Add.</p><pre><strong>Input:</strong> a = 1, b = 2\n<strong>Output:</strong> 3\n</pre>"


class RunExamplesTests(unittest.TestCase):
    def outcome(self, body, description=DESCRIPTION):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            (folder / "README.md").write_text(description, encoding="utf-8")
            file = folder / "solution.py"
            file.write_text(f"class Solution:\n    def add(self, a, b):\n        {body}\n", encoding="utf-8")
            return run_examples.run(folder, file)

    def test_right_answer_passes(self):
        self.assertEqual(self.outcome("return a + b"), ("passed", "1 examples"))

    def test_wrong_answer_fails(self):
        self.assertEqual(self.outcome("return a - b")[0], "failed")

    def test_error_fails(self):
        self.assertEqual(self.outcome("return a / 0")[0], "failed")

    def test_problem_with_more_than_1_right_answer_is_skipped(self):
        self.assertEqual(self.outcome("return 3", DESCRIPTION + "Return any valid answer.")[0], "skipped")

    def test_spaces_inside_text_inputs_are_kept(self):
        inputs, output = run_examples.examples('<pre>Input: grid = [" /","  "]\nOutput: 1\n</pre>')[0]
        self.assertEqual((inputs, output), ([("grid", [" /", "  "])], 1))


if __name__ == "__main__":
    unittest.main()
