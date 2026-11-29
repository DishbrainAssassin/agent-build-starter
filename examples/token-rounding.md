# The one-unit rounding error

A reader received a token amount as the decimal string `9007199254740993`. Converting it directly to a JavaScript `Number` produced `9007199254740992`. The operation succeeded, and the result looked like a valid amount. The bug was recording a different quantity instead of admitting the destination could not safely store it.

## Turn the failure into a rule

**Rule for this example:** accept nonnegative whole units from decimal strings only when they fit within JavaScript's safe integer range. Otherwise return `null` and do not record an amount. This is a limit of this example's destination, not a limit on tokens; a system designed to store `BigInt` or exact decimal strings could preserve larger amounts instead.

| Input string | Expected | Why test it? |
|---|---|---|
| `9007199254740991` | Accept exactly | The largest safe integer must still work. |
| `9007199254740992` | Refuse | This value is representable, but is outside the safe integer range. |
| `9007199254740993` | Refuse | This reproduces the original one-unit error. |

Run `node --test examples/token-rounding.test.mjs` from the repo root. The first test demonstrates the old conversion using synthetic input; the others check the corrected rule. No wallet, network, or dependencies are needed.

## What to protect in your own project

Move the assertion to your real reader or storage boundary, not just a sample conversion function. Feed in the original string, assert that no rounded record is written, and keep the valid boundary as a control. If that rule must survive future edits, put those checks in your reviewed baseline. This optional example does **not** add a token rule to the starter’s default CI.
