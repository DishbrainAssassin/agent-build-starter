import {test} from "node:test";
import assert from "node:assert/strict";
import {status} from "../src/status.mjs";

test("freshness uses the last success, including the cutoff boundary", () => {
  assert.equal(status(80, 100, 20), "fresh");
  assert.equal(status(79, 100, 20), "stale");
});
test("missing or impossible evidence is never fresh", () => {
  for (const args of [[null,100,20],[101,100,20],[100,100,-1],[NaN,100,20]])
    assert.equal(status(...args), "unknown");
});
