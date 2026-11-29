# Agent Build Starter

A small GitHub template for building software with coding agents. The builder can propose changes; a separate reviewer owns the checks; the owner decides what goes live. The [build playbook](BUILD-PLAYBOOK.md) takes a project from prototype to private release. The template includes a working example rather than a copy of any production application.

## Status: experimental

The example [passed its GitHub checks and produced a receipt](https://github.com/DishbrainAssassin/agent-build-starter/actions/runs/46274373839). A [deliberately broken version failed](https://github.com/DishbrainAssassin/agent-build-starter/actions/runs/46274212781) and got no receipt. The same approach also passed on the author's private project. It has not yet been independently validated on an unrelated project.

A receipt tells you which Git tree passed the configured tests. It does not prove the software is secure, approve a deployment, or block a merge by itself. When adopting the template, configure your own branch rules and reviewer, then try a deliberately failing change before relying on it.

## 90-second walkthrough: use the role cards

Start with an owner's brief: “Our reader silently changes some large token amounts. Refuse amounts we can’t store exactly, keep valid ones working, and don’t deploy.” Give each person or agent their [role card](examples/role-cards.md) and the same brief.

- **Builder (0:00–0:30):** Reproduce the [rounding bug](examples/token-rounding.md): the input `9007199254740993` comes back as `9007199254740992`. Fix the reader on a branch and show that it now refuses the input. Hand the reviewer the revision, the test, and the expected result, not just “fixed.”
- **Reviewer (0:30–1:00):** Ask, “Would this fix pass by refusing every amount?” Try `9007199254740991`, the largest safe integer. It must come back unchanged. Check both cases on the proposed merge revision and tell the release manager what passed or why you’re sending it back.
- **Release Manager (1:00–1:30):** Match the files about to ship to the passing receipt. If they differ, stop and get a fresh check. If they match, tell the owner which revision was reviewed, what the tests covered, and how to undo it. **The owner decides whether to release.**

Working solo? Use the cards as three passes over the change and call it self-review, not independent approval. To try the example, run `node --test examples/token-rounding.test.mjs`; it needs no wallet or network.

## Start a project

1. Create a private repository from this template. Pick a real reviewer with write access, using **a different GitHub identity** from the builder. From the root run `python3 assurance/owners.py @reviewer`, inspect `.github/CODEOWNERS`, then commit. Until the rules below are active this is a review aid, not a merge lock.
2. Replace `src/status.mjs` and its tests. List the project's specific promises in `assurance/obligations.md`. Edit `assurance/surfaces.txt` for tests, fixtures, policy, package scripts, lockfiles and release paths, then regenerate CODEOWNERS. Entries use root-relative paths, simple wildcards or `directory/*` for its whole subtree.
3. Put lockfile-based dependency setup in `assurance/install.sh` and offline checks in `assurance/check.sh`. The sample uses Node 22 and no packages. Open a private trial PR and confirm both the passing case and that a failing assertion blocks the receipt.
4. In default-branch rules require pull requests, CODEOWNER review, dismissal of stale approvals, approval after the latest push, and the **Candidate receipt** GitHub Actions check. Require branches up to date or use a tested merge queue. Restrict bypass, direct pushes, force pushes and deletion. If rules aren't available on your plan, do not claim enforced review. For a stronger boundary enforce an independently managed required workflow/ruleset; a same-repo workflow alone is editable.
5. Keep release credentials out of build jobs. Give production deployment and invitations their own manual approval. From a trusted checkout, use `bash assurance/verify-receipt.sh OWNER/REPO RUN_ID REVISION` to compare the release tree to the receipt, especially after a squash or rebase. Never treat a passing test as permission to release.

## Everyday use

`assurance/baseline/*.test.mjs` is a small set of stable product rules. CI mounts the **base branch's version** read-only, outside the candidate, and runs those tests in their own offline container. The PR cannot replace its own prior assertions by changing the corresponding test files. A genuinely changed requirement needs a separately reviewed policy transition. On the very first bootstrap PR there is no prior baseline. This does not protect against an administrator bypassing review or an unprotected workflow being replaced.

- **Builder:** start each task with `git worktree add -b task/example ../task-example HEAD`. Record scope, acceptance criteria, forbidden actions and reversal. A worktree prevents accidental file collisions; it is not a security sandbox.
- **Reviewer:** inspect the change against the obligations. Protect test code, fixtures and the checks themselves. A modified assertion is a review trigger, not automatically cheating. A truly hidden test stays in a separately permissioned reviewer system; do not pass its token or source to candidate code. Test via observable output with synthetic inputs. A single shared account cannot provide independent sign-off.
- **Verifier:** each PR tests GitHub's proposed merge revision. Only tracked files go into the container. Dependency installation has network but no repository token or product credentials; the check phase has no network. The receipt job runs separately and records the exact commit, tree and run. This is test evidence, not a signature, formal proof or permanent archive. Pin your own approved container digest for reproducible environments.
- **Owner:** scope the first private batch, review evidence, merge or return it, and release separately. Maintain a short decision log: symptom, rule, test, observed result, remaining unknown. Retire obsolete checks only with reviewer explanation.

## Backtesting

### Optional reviewer-held cases

On a separate trusted Linux reviewer machine, export the proposed tree to a clean directory (`git archive REV | tar -x -C EMPTY_DIR`). Keep a JSON file outside that directory, e.g. `[{"input":{"lastSuccess":79,"now":100,"maxAge":20},"expected":"stale"}]`. Run the trusted copy of `python3 assurance/reviewer.py EMPTY_DIR PRIVATE_CASES.json IMAGE_ID`. The candidate's `assurance/probe.mjs` receives one synthetic input; the expected result and the other cases are never mounted. Replace the probe with your own product's public behavior. This runner is optional and separate from ordinary PR CI. Never use sensitive customer data as inputs.

### Repository history

`python3 assurance/history.py HEAD` scans every reachable commit against today's sensitive path list; `--base <sha>` lists changed paths for one candidate. Renames appear as delete/add and merges may count a branch change twice. These are review signals, not historic policy violations. Separately replay one stable invariant on known-bad, fixed and current revisions, using frozen inputs. Report obsolete interfaces as not applicable; don't represent a repository test as evidence of live-service health.

## Origin and scope

Independent implementation inspired by the isolated changes, protected tests and candidate-bound evidence described in [Selûne](https://github.com/CharlesHoskinson/selune). No Selûne code, product data, keys, deployment scripts or private project history is included. No automatic conflict replay, solver proofs, hidden-test service or production deployer is shipped.
