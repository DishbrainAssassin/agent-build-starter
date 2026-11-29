"""Render a CODEOWNERS file at setup; inspect the diff before committing."""
import pathlib
import re
import sys

owner, = sys.argv[1:]
if not re.fullmatch(r"@[A-Za-z0-9][A-Za-z0-9-]*(/[A-Za-z0-9][A-Za-z0-9_-]*)?", owner):
    sys.exit("Supply @reviewer or @org/team with write access.")
paths = pathlib.Path("assurance/surfaces.txt").read_text().splitlines()
lines = ["/" + (p[:-1] + "**" if p.endswith("/*") else p) + " " + owner
         for p in paths if p and not p.startswith("#")]
pathlib.Path(".github/CODEOWNERS").write_text("\n".join(lines) + "\n")
