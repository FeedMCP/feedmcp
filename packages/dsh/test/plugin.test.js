// npm test: validates DSH bundle declaration, cordis.patch.yml, SKILL.md frontmatter + UTM attribution,
// and verifies live unauthenticated MCP initialize + tools/list + free find against api.feedmcp.com/mcp.
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");

const root = path.join(__dirname, "..");
const MCP_URL = "https://api.feedmcp.com/mcp";

test("package.json declares a valid DSH bundle manifest", () => {
  const pkg = JSON.parse(fs.readFileSync(path.join(root, "package.json"), "utf8"));
  assert.strictEqual(pkg.name, "@feedmcp/dsh");
  assert.strictEqual(pkg.dsh?.bundle?.patch, "./cordis.patch.yml");
  assert.ok(fs.existsSync(path.join(root, pkg.dsh.bundle.patch)));
  assert.ok(pkg.keywords.includes("dsh-plugin"));
  assert.ok(pkg.keywords.includes("deepseek-harness"));
  assert.ok(String(pkg.homepage || "").includes("utm_source=dsh_plugin"));
  for (const f of pkg.files) {
    assert.ok(fs.existsSync(path.join(root, f)), `${f} is listed in files but missing`);
  }
});

test("index.js exports patch and skills paths", () => {
  const entry = require(path.join(root, "index.js"));
  assert.ok(fs.existsSync(entry.patch));
  assert.ok(fs.existsSync(entry.skills));
});

test("cordis.patch.yml wires dsh-mcp-client and dsh-skill-filesystem", () => {
  const patch = fs.readFileSync(path.join(root, "cordis.patch.yml"), "utf8");
  assert.match(patch, /name: '@deepseek-ai\/dsh-mcp-client'/);
  assert.match(patch, /serverName: feedmcp/);
  assert.match(patch, /transport: streamable-http/);
  assert.ok(patch.includes(`url: ${MCP_URL}`));
  assert.match(patch, /process\.env\.FEEDMCP_API_KEY/);
  assert.match(patch, /name: '@deepseek-ai\/dsh-skill-filesystem'/);
  assert.match(patch, /resolve\('@feedmcp\/dsh\/package\.json'\)/);
});

test("bundled skill has valid frontmatter and dsh_plugin attribution link", () => {
  const text = fs.readFileSync(path.join(root, "skills/feedmcp-data/SKILL.md"), "utf8");
  const front = text.match(/^---\n([\s\S]*?)\n---\n/);
  assert.ok(front, "YAML frontmatter missing");
  assert.match(front[1], /^name: feedmcp-data$/m);
  assert.match(front[1], /^description: .+/m);
  assert.match(front[1], /^whenToUse: .+/m);
  assert.ok(text.includes("https://feedmcp.com/zh/console/keys/?utm_source=dsh_plugin"));
  assert.ok(text.includes("https://feedmcp.com/console/keys/?utm_source=dsh_plugin"));
});

async function rpc(id, method, params) {
  const res = await fetch(MCP_URL, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      accept: "application/json, text/event-stream",
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, ...(params ? { params } : {}) }),
  });
  assert.strictEqual(res.status, 200);
  return res.json();
}

test("remote MCP server answers initialize, tools/list, and find without a key", async () => {
  const init = await rpc(1, "initialize", {
    protocolVersion: "2025-06-18",
    capabilities: {},
    clientInfo: { name: "dsh-feedmcp-test", version: "0.1.0" },
  });
  assert.strictEqual(init.result.serverInfo.name, "feedmcp");

  const list = await rpc(2, "tools/list");
  const names = list.result.tools.map((t) => t.name).sort();
  assert.deepStrictEqual(names, ["account", "call", "describe", "find"]);

  const found = await rpc(3, "tools/call", {
    name: "find",
    arguments: { query: "小红书 笔记评论" },
  });
  assert.ok(!found.result.isError);
  assert.match(found.result.content[0].text, /xiaohongshu/);
});
