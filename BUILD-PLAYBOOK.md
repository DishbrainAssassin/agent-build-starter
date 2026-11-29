# From first prototype to private release

This is the development method, not a required application stack. One person can cover multiple roles while prototyping. Do not call self-review independent approval.

| Stage | Artifact | Exit condition |
|---|---|---|
| Define one private batch | A brief naming the user problem, allowed edits, off-limits actions, observable acceptance tests and rollback | Owner authorizes the batch, not publication or deployment |
| Build in a worktree | One branch, a small implementation and synthetic fixtures | Demonstrate the intended behavior and one case that must refuse or remain unknown |
| Test the merge candidate | Offline run, clean build, protected-path diff and exact-tree receipt | Required checks pass on the combined change, not merely the builder's original branch |
| Review independently | Reviewer notes which checks changed, any coverage lost and what hasn't been tested | Reviewer signs off the same revision; stale sign-off is not reused |
| Merge privately | A traceable commit and a short record of results | Tree still matches; no production action follows implicitly |
| Prove operational readiness | A separate observation window, fresh timestamps, explicit failure threshold and rollback owner | Owner separately authorizes deployment, feature switch, external invite or publishing |

## Copy for the next task

For a sample handoff, see the [optional role cards](examples/role-cards.md). For a filled-in example of a rule worth protecting, see [the one-unit rounding error](examples/token-rounding.md).

```text
User-visible outcome:
Allowed change / out of scope:
Rule that must stay true:
Synthetic input -> expected result:
Bad or missing input -> expected refusal:
Known historical failure to replay (if relevant):
Evidence for this exact tree:
What the evidence cannot show:
Independent reviewer / release owner:
How to undo:
```

## What to keep from each iteration

Keep one short record per recurring failure: symptom, reproduced input, fix, regression test and observed result. Promote only stable requirements into mandatory checks. When an outside service must prove reliable over time, use live observations for that decision; a passing offline replay only establishes what the application does with its inputs.
