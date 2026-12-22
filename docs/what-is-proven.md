# What is proven

Each claim this project makes, with its proof. The tests are in [`tests/`](https://github.com/ataturhan21/Leetcode-Solutions/tree/main/tests), and [GitHub Actions](https://github.com/ataturhan21/Leetcode-Solutions/actions/workflows/solution-index.yml) runs them. "Start run" is `./start.sh`, whose output is on the [demo page](index.md).

| Claim | Proof | State |
| --- | --- | --- |
| A fresh clone runs with 1 command | Start run; the `start` job in GitHub Actions repeats it | proven |
| 589 Python solutions give the answers printed in their problem descriptions | Start run: 589 passed, 0 failed. The command fails when 1 answer is wrong | proven |
| The checker catches a wrong answer | `test_run_examples.py`: `test_wrong_answer_fails`, `test_error_fails` | proven |
| Every Python file has valid syntax | "Check every Python file parses" step in GitHub Actions | proven |
| The repository holds 782 Python, 178 SQL and 23 JavaScript solution files | `python3 scripts/build_index.py --check`, repeated in GitHub Actions | proven |
| The language lists match the files | `python3 scripts/build_index.py --check`; `test_build_index.py`, 5 tests | proven |
| Building the lists never runs a solution | `scripts/build_index.py` imports only `argparse`, `re`, `pathlib` and `urllib.parse`, and reads files as text | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| The other 193 Python solutions are right | 79 need classes that only LeetCode provides, 62 have more than 1 right answer, 37 have examples that are not plain values, and 15 have another form | not proven |
| The SQL and JavaScript solutions are right | They are not run here | not proven |
| Each solution passes LeetCode's full hidden tests, or is fast enough there | Only the printed examples are run. LeetCode does not publish its tests | not proven |
| The recorded times are exact | They are copied from the `Notes.md` files, not measured | not proven |
