import assert from "node:assert/strict";
import test from "node:test";

// Synthetic reader for a destination that only supports safe Number integers.
function readUnits(raw) {
  if (typeof raw !== "string" || !/^[0-9]+$/.test(raw)) return null;
  const value = Number(raw);
  return Number.isSafeInteger(value) ? value : null;
}

test("old conversion silently changes the amount by one unit", () => {
  const raw = "9007199254740993";
  assert.equal(String(Number(raw)), "9007199254740992");
  assert.notEqual(String(Number(raw)), raw);
});

test("zero and the largest safe amount still work", () => {
  assert.equal(readUnits("0"), 0);
  assert.equal(readUnits("9007199254740991"), 9007199254740991);
});

test("unsafe amounts and non-decimal inputs are refused", () => {
  for (const raw of ["9007199254740992", "9007199254740993", "1.5", "-1", "", null, 42]) {
    assert.equal(readUnits(raw), null);
  }
});
