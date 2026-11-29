"""Classify protected-surface changes, never execute historical code. Run from repo root."""
import argparse
import collections
import fnmatch
import json
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args])


def inspect(base, tip, patterns):
    fields = git("diff", "--no-renames", "--name-status", "-z", base, tip).split(b"\0")
    result = collections.Counter()
    paths = []
    for op, path in zip(fields[::2], fields[1::2]):
        path = path.decode("utf-8", "surrogateescape")
        if any(fnmatch.fnmatchcase(path, p) for p in patterns):
            result[op.decode()] += 1
            paths.append([op.decode(), path])
    return result, paths


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tip", nargs="?", default="HEAD")
    ap.add_argument("--base")
    ap.add_argument("--policy", default="assurance/surfaces.txt")
    args = ap.parse_args()
    with open(args.policy) as f:
        patterns = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    tip = git("rev-parse", "--verify", args.tip + "^{commit}").decode().strip()
    if args.base:
        _, paths = inspect(args.base, tip, patterns)
        print(json.dumps({"tip": tip, "review_surfaces": paths}, indent=2))
        return
    pairs = git("rev-list", "--parents", tip).decode().splitlines()
    empty = git("hash-object", "-t", "tree", "--stdin").decode().strip()
    total, touched, removed = collections.Counter(), 0, 0
    for pair in pairs:
        rev, *parents = pair.split()
        counts, _ = inspect(parents[0] if parents else empty, rev, patterns)
        total.update(counts)
        touched += bool(counts)
        removed += bool(counts["D"])
    print(json.dumps(dict(tip=tip, reachable_commits=len(pairs), flagged_commits=touched,
                          deletion_commits=removed, path_events=total,
                          basis="Each commit vs first parent; merge changes may repeat. Flags request review, not findings."), indent=2))


if __name__ == "__main__":
    main()
