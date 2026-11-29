// This file runs from a reviewer-owned mount. Load the candidate by explicit location.
import test from "node:test";
import assert from "node:assert/strict";
import {pathToFileURL} from "node:url";
import {resolve} from "node:path";
const {status} = await import(pathToFileURL(resolve("src/status.mjs")));
test("missing, future, and expired observations must not be fresh", () => {
  assert.equal(status(null,100,20), "unknown");
  assert.equal(status(101,100,20), "unknown");
  assert.equal(status(79,100,20), "stale");
  assert.equal(status(80,100,20), "fresh");
});
