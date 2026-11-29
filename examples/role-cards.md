# Three role cards for one change

Copy a card into a task brief for a person or coding agent. Name the owner and the specific change first. These are responsibilities, not three accounts you have to create. On a solo project you can do all three jobs; describe that honestly as a self-review.

### Builder

**Assignment:** Finish the approved change on its own branch. You can make routine implementation choices and run tests without asking at every step. Stop if you need broader access, a different product rule, or a change outside the brief.

**Hand off:** “On revision ___, input ___ now produces ___. I also tried ___, which should be refused. I changed these tests: ___. What I could not verify: ___.” Don’t grant your own change independent approval or treat a passing check as permission to release.

### Reviewer

**Assignment:** Try to disprove the builder's claim on the proposed merge revision. Pick a boundary case yourself. Check whether an assertion, fixture, or workflow changed in a way that makes the result easier to pass. Use a different identity from the builder if independent sign-off is required.

**Hand off:** “I checked revision ___ against rule ___. My counterexample was ___; the result was ___. I recommend accepting it / returning it because ___.” If the code changes, recheck the affected evidence instead of carrying forward the old approval.

### Release Manager

**Assignment:** Compare the proposed release tree with the passing receipt. Check that the review covers that revision and that someone knows how to revert it. If the tree differs or the required review is missing, hold the release.

**Hand off to the owner:** “Revision ___ matches receipt ___. The reviewer verified ___. Rollback is ___. Still unverified: ___. Ready for your release decision / held because ___.” Preparing the release is not approval to deploy, publish, or invite users.

## Example handoff

For the [rounding bug](token-rounding.md), the builder shows that an oversized amount is refused. The reviewer tries the largest **valid** amount as well: a fix that rejects every amount would otherwise look good. The release manager matches the receipt to that reviewed revision; the owner decides whether it goes live.
