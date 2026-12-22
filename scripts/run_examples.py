#!/usr/bin/env python3
"""Run each Python solution on the examples printed in its own problem description.

Each solution runs in its own process with a time limit. A problem is skipped, with a
reason, when its examples cannot be read as plain values (linked lists, trees, class designs, "any order" answers).
"""

import argparse
import ast
import collections
import html
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIME_LIMIT = 10
PRELUDE = """
from bisect import *; from collections import *; from functools import *; from heapq import *
from itertools import *; from operator import *; from math import *; from typing import *
from builtins import pow
import bisect, collections, functools, heapq, itertools, json, math, operator, random, re, string, sys
sys.setrecursionlimit(100000)
"""
# "any order" answers are right in more than 1 form, so a plain comparison cannot judge them.
OPEN_ANSWER = re.compile(r"any order|any of them|any valid|multiple (valid )?(answers|solutions)|any one of|return any\b|any (array|matrix|permutation)", re.I)


def examples(text):
    """Return [(inputs, output)] as Python values, or raise ValueError when they are not plain values."""
    text = re.sub(r"<sup>.*?</sup>", "", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\xa0", " ")
    found = []
    for match in re.finditer(r"Input:?\s*(.+?)\s*Output:?\s*(.+?)\s*(?:\n|Explanation|$)", text, re.S):
        names = {"true": "True", "false": "False", "null": "None"}
        raw = [re.sub(r"\b(true|false|null)\b", lambda m: names[m.group()], part) for part in match.groups()]
        try:
            call = ast.parse("f(" + raw[0].replace("\n", " ") + ")", mode="eval").body
            inputs = [(word.arg, ast.literal_eval(word.value)) for word in call.keywords]
            if call.args or not inputs:
                raise ValueError("unnamed inputs")
            found.append((inputs, ast.literal_eval(raw[1].strip())))
        except (SyntaxError, ValueError) as error:
            raise ValueError("examples are not plain values") from error
    if not found:
        raise ValueError("no examples in the description")
    return found


def public_methods(source):
    """Return the methods of class Solution that no other method calls."""
    for node in ast.parse(source).body:
        if isinstance(node, ast.ClassDef) and node.name == "Solution":
            called = {item.attr for item in ast.walk(node) if isinstance(item, ast.Attribute)}
            return [item for item in node.body if isinstance(item, ast.FunctionDef) and item.name not in called]
    raise ValueError("no Solution class")


def plain(value):
    """Turn tuples into lists, as LeetCode does."""
    return [plain(item) for item in value] if isinstance(value, (list, tuple)) else value


def run(folder, file):
    source = file.read_text(encoding="utf-8")
    description = (folder / "README.md").read_text(encoding="utf-8", errors="replace")
    try:
        cases = examples(description)
        public = public_methods(source)
        if re.search(r"\b(ListNode|TreeNode|Node|ArrayReader)\b", source):
            raise ValueError("needs a class that only LeetCode provides")
        if OPEN_ANSWER.search(re.sub(r"<[^>]+>", "", description)):
            raise ValueError("more than 1 right answer")
        fits = [item for item in public if len(item.args.args) - 1 == len(cases[0][0])]
        if not fits:
            raise ValueError("inputs do not match the method")
        name = fits[-1].name
    except (OSError, ValueError) as error:
        return "skipped", str(error)
    for inputs, expected in cases:
        values = [value for _, value in inputs]
        code = f"{PRELUDE}\n{source}\nprint('\\n@@' + repr(Solution().{name}(*{values!r})))\n"
        try:
            done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=TIME_LIMIT)
        except subprocess.TimeoutExpired:
            return "failed", f"over {TIME_LIMIT} seconds"
        if done.returncode:
            return "failed", (done.stderr.strip().splitlines() or ["error"])[-1]
        try:
            answer = ast.literal_eval(done.stdout.rsplit("@@", 1)[1].strip())
        except (ValueError, SyntaxError, IndexError):
            return "skipped", "answer is not a plain value"
        answer = plain(answer)
        same = abs(answer - expected) < 1e-4 if isinstance(answer, float) else answer == expected
        if answer is None and expected is not None:
            return "skipped", "changes its input instead of returning an answer"
        if not same:
            return "failed", f"{inputs} gave {answer!r}, expected {expected!r}"
    return "passed", f"{len(cases)} examples"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4, help="solutions to run at the same time")
    parser.add_argument("names", nargs="*", help="only these problem folders")
    options = parser.parse_args()
    folders = [ROOT / name for name in options.names] or [p for p in ROOT.iterdir() if re.match(r"\d+-", p.name)]
    pairs = [(folder, file) for folder in folders for file in sorted(folder.glob("*.py"))]
    pairs.sort(key=lambda pair: (int(pair[0].name.split("-")[0]), pair[1].name))
    with ThreadPoolExecutor(options.jobs) as pool:
        results = list(pool.map(lambda pair: run(*pair), pairs))
    totals = collections.Counter(state for state, _ in results)
    reasons = collections.Counter(reason for state, reason in results if state == "skipped")
    for (folder, _), (state, reason) in zip(pairs, results):
        if state == "failed":
            print(f"FAILED {folder.name}: {reason[:200]}")
    print(f"Python solutions: {len(pairs)}")
    print(f"  passed all their examples: {totals['passed']}")
    print(f"  failed an example:         {totals['failed']}")
    print(f"  skipped:                   {totals['skipped']}")
    for reason, count in reasons.most_common():
        print(f"    {count:>4}  {reason}")
    if totals["failed"] or not totals["passed"]:
        sys.exit(1)
    print(f"OK: {totals['passed']} solutions give the answers printed in their problem descriptions")


if __name__ == "__main__":
    main()
