const assert = require("node:assert/strict");
const test = require("node:test");
const { matches, searchRank, selectedIds } = require("../pages/catalog.js");

const known = { name: "Kata Containers", description: "Runs lightweight virtual machines",
  category: "Container runtimes", metadata: { host: ["Linux", "Hardware virtualization"] } };
const unknown = { ...known, metadata: {} };
const check = (resource, query) => matches(resource, new URLSearchParams(query), ["host"]);

test("finds name and description words with a selected category", () => {
  assert.equal(check(known, "q=KATA+virtual&category=Container+runtimes"), true);
  assert.equal(check(known, "q=Kata&category=MicroVM+tools"), false);
});

test("distinguishes a documented requirement from missing metadata", () => {
  assert.equal(check(known, "host=Linux"), true);
  assert.equal(check(unknown, "host=Linux"), false);
  assert.equal(check(unknown, "host=unknown"), true);
  assert.equal(check(known, "host=unknown"), false);
  assert.equal(check(unknown, ""), true);
});

test("combines an atlas outcome with text search and keeps unassessed listings discoverable", () => {
  const item = { ...known, atlas_status: "component_only" };
  assert.equal(check(item, "q=Kata&outcome=component_only"), true);
  assert.equal(check(item, "outcome=source_review_only"), false);
  assert.equal(check(unknown, "outcome=component_only"), false);
  assert.equal(check(unknown, ""), true);
});

test("finds deployment fields and ranks a project name ahead of mentions", () => {
  const match = (item, q) => matches(item, new URLSearchParams({ q }), ["host", "deployment"]);
  const item = { ...known, id: "kata-containers", metadata: { deployment: ["Self-hosted"] } };
  assert.equal(match(item, "self hosted kata"), true);
  assert.equal(match(item, "песочница"), false);
  assert.ok(searchRank(item, "kata containers") < searchRank({ name: "Other", id: "other" }, "kata containers"));
});

test("shared comparisons accept three distinct catalog IDs", () => {
  const ids = new Map(["a", "b", "c", "d"].map(id => [id, id]));
  assert.deepEqual(selectedIds("missing,a,a,b,c,d", ids), ["a", "b", "c"]);
  assert.deepEqual(selectedIds("", ids), []);
});
