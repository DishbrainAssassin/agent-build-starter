"""Trusted reviewer-side black-box oracle. Only individual inputs enter the offline container."""
import argparse
import json
import pathlib
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("bundle", type=pathlib.Path, help="clean archive extracted for this exact candidate")
parser.add_argument("cases", type=pathlib.Path, help="reviewer-owned JSON array outside the bundle")
parser.add_argument("image", help="locally available immutable Docker image ID (sha256:...)")
args = parser.parse_args()
import re
if not re.fullmatch(r"sha256:[a-f0-9]{64}", args.image):
    parser.error("use docker image inspect --format '{{.Id}}' IMAGE")
bundle = args.bundle.resolve()
cases_path = args.cases.resolve()
if cases_path.is_relative_to(bundle):
    parser.error("keep answers outside the candidate bundle")
cases = json.loads(cases_path.read_text())
if not isinstance(cases, list) or not cases:
    parser.error("nonempty case list required")
for i, case in enumerate(cases, 1):
    if set(case) != {"input", "expected"}:
        parser.error("each case needs input and expected")
    # No environment inheritance, socket mount, test source, expected output, or next case in container.
    argv = ["docker","run","--rm","--pull=never","-i","--network","none","--read-only",
            "--user","65534:65534","--cap-drop","ALL","--security-opt","no-new-privileges",
            "--pids-limit","64","--memory","128m","--cpus","0.5","--ulimit","fsize=65536:65536",
            "--tmpfs","/tmp:rw,noexec,size=8m","-v",f"{bundle}:/candidate:ro","-w","/candidate",
            args.image,"timeout","10","node","assurance/probe.mjs"]
    # Only the verdict leaves the reviewer. Bound and discard untrusted candidate output.
    with tempfile.TemporaryFile() as out:
        import resource
        run = subprocess.run(argv, input=json.dumps(case["input"]).encode(), stdout=out,
                             stderr=subprocess.DEVNULL, timeout=40,
                             preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_FSIZE,(65536,65536)))
        out.seek(0)
        try:
            actual = json.dumps(json.load(out), sort_keys=True, allow_nan=False)
        except (ValueError, UnicodeError):
            actual = None
    if run.returncode or actual != json.dumps(case["expected"],sort_keys=True, allow_nan=False):
        raise SystemExit(f"reviewer case {i}: FAIL")
print(f"PASS: {len(cases)} reviewer cases")
