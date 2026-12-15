# prevents: a test suite that stays green when source logic is broken
"""Plant single-line bugs in a copy of the repo; every one must fail the tests."""
import os
import shutil
import subprocess
import sys
import tempfile

MUTANTS = [
    ("govkit/roadmap.py", 'q = max([pos[d] + 1 for d in it["deps"]], default=0)',
     'q = max([pos[d] for d in it["deps"]], default=0)'),
    ("govkit/roadmap.py", "it = min(ready, key=lambda x: ids[x[\"id\"]])",
     "it = max(ready, key=lambda x: ids[x[\"id\"]])"),
    ("govkit/prioritize.py", 'key=lambda x: (-x["score"], x["id"])',
     'key=lambda x: (x["score"], x["id"])'),
    ("govkit/kpi.py", 'ok = k["target"] > k["baseline"] if up else k["target"] < k["baseline"]',
     'ok = k["target"] < k["baseline"] if up else k["target"] < k["baseline"]'),
]


def run_tests(cwd):
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"],
                          cwd=cwd, capture_output=True, text=True).returncode


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    caught = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, (rel, old, new) in enumerate(MUTANTS):
            work = os.path.join(tmp, str(i))
            shutil.copytree(root, work, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "build"))
            path = os.path.join(work, rel)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            if text.count(old) != 1:
                print(f"mutant {i}: anchor not found exactly once in {rel}")
                return 2
            if i == 0 and run_tests(work) != 0:
                print("baseline tests fail in the copy")
                return 2
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text.replace(old, new))
            rc = run_tests(work)
            print(f"mutant {i} {rel}: {'caught' if rc != 0 else 'SURVIVED'}")
            caught += rc != 0
    print(f"mutants {caught}/{len(MUTANTS)} caught")
    return 0 if caught == len(MUTANTS) else 1


if __name__ == "__main__":
    sys.exit(main())
