# LeetCode Solutions

**Live demo:** <https://ataturhan21.github.io/Leetcode-Solutions/> (a recorded run with its output)

My collection of LeetCode solutions in Python, SQL, and JavaScript, organized into directories by problem identifier and title.

Each problem directory holds the problem description (`README.md`), the solution file, and in some cases a `Notes.md` recording the time taken. The submissions follow LeetCode's problem-specific interfaces; they are not a standalone application.

**589 Python solutions give the answers printed in their own problem descriptions.** [What is proven, and what is not](docs/what-is-proven.md)

[LeetCode profile](https://leetcode.com/u/ataturhan/)

## Start with 1 command

```bash
./start.sh              # every Python solution, under 1 minute
./start.sh 1-two-sum    # 1 problem
```

It needs [uv](https://docs.astral.sh/uv/getting-started/installation/). It runs each Python solution on the examples in its problem description and compares the answers. Problems that a plain comparison cannot judge are skipped, with the reason. On Windows, run it in Git Bash or WSL.

## Browse by language

- [Python solutions](docs/solutions-python.md)
- [SQL solutions](docs/solutions-sql.md)
- [JavaScript solutions](docs/solutions-javascript.md)

The indexes link directly to the committed solution files and show the time taken recorded in `Notes.md` where one exists. Folder identifiers follow this repository's export naming and may differ from the problem numbers displayed on LeetCode.

## Refresh the indexes

From the repository root with Python 3 (use `python` instead of `python3` on Windows):

```bash
python3 scripts/build_index.py
python3 scripts/build_index.py --check
python3 -m unittest discover -s tests -v
```

The last command runs the tests of both scripts, as CI does.

The generator scans filenames and reads `Notes.md` text; it does not import or execute submissions. Commit the updated `docs/solutions-*.md` files when adding or removing solutions.

## Copyright

© Ata Turhan. All rights reserved. This repository has no open-source license: its code may not be copied, modified or redistributed.
