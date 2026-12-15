# prevents: committed reports drifting from what the code generates
"""Rewrite ROADMAP.md and out/*.txt from the data files."""
import os
import shutil
import subprocess
import sys
import tempfile

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with tempfile.TemporaryDirectory() as tmp:
    res = subprocess.run([sys.executable, "-m", "govkit.generate", tmp], cwd=root,
                         capture_output=True, text=True)
    if res.returncode:
        sys.exit(res.stderr)
    names = res.stdout.split()
    if len(names) < 7:
        sys.exit(f"only {len(names)} files generated")
    for n in names:
        dest = os.path.join(root, "ROADMAP.md" if n == "ROADMAP.md" else os.path.join("out", n))
        shutil.copyfile(os.path.join(tmp, n), dest)
print(f"regen: {len(names)} files")
