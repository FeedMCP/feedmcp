// Config-only DeepSeek Harness bundle: cordis.patch.yml wires the MCP client and bundled skill.
const path = require("node:path");

module.exports = {
  patch: path.join(__dirname, "cordis.patch.yml"),
  skills: path.join(__dirname, "skills"),
};
