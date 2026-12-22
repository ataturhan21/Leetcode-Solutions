# LeetCode solutions: recorded run

**589 Python solutions give exactly the answers printed in their own problem descriptions. 0 give a wrong one.**

This is the real output of 1 command, `./start.sh`, run on the current code. For each of the 782 Python solutions it reads the examples in the problem description, runs the solution on them and compares the answers. The other 193 are skipped, with the reason, because a plain comparison cannot judge them.

## Output

```text
Python solutions: 782
  passed all their examples: 589
  failed an example:         0
  skipped:                   193
      79  needs a class that only LeetCode provides
      62  more than 1 right answer
      37  examples are not plain values
       9  changes its input instead of returning an answer
       3  inputs do not match the method
       2  no Solution class
       1  answer is not a plain value
OK: 589 solutions give the answers printed in their problem descriptions
```

## Try 1 problem

```bash
git clone https://github.com/ataturhan21/Leetcode-Solutions.git
cd Leetcode-Solutions
./start.sh 1-two-sum
```

Leave out the name to run all of them, which takes under 1 minute on a laptop. It needs [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Browse the solutions

- [Python, 782 files](https://github.com/ataturhan21/Leetcode-Solutions/blob/main/docs/solutions-python.md)
- [SQL, 178 files](https://github.com/ataturhan21/Leetcode-Solutions/blob/main/docs/solutions-sql.md)
- [JavaScript, 23 files](https://github.com/ataturhan21/Leetcode-Solutions/blob/main/docs/solutions-javascript.md)

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/Leetcode-Solutions)
