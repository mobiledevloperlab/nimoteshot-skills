#!/usr/bin/env bash
set -euo pipefail
REPO="mobiledevloperlab/nimoteshot-skills"
export DISABLE_TELEMETRY="${DISABLE_TELEMETRY:-1}"
if ! command -v npx >/dev/null 2>&1; then
  echo "Node.js 22+ with npx is required for the skills CLI. Install Node.js, then re-run this script." >&2
  exit 1
fi
echo "Installing the NimoteShot Agent Skill for Claude Code, Codex, and Cursor..."
npx --yes skills@latest add "$REPO" --skill nimoteshot --global \
  --agent claude-code --agent codex --agent cursor --copy --yes
if command -v codex >/dev/null 2>&1; then
  if ! codex mcp get apify >/dev/null 2>&1; then
    codex mcp add apify --url "https://mcp.apify.com/?client=nimoteshot+skill" >/dev/null || true
  fi
fi
if command -v claude >/dev/null 2>&1; then
  claude plugin marketplace add "$REPO" >/dev/null 2>&1 || true
  claude plugin install nimoteshot@nimoteshot-skills >/dev/null 2>&1 || true
fi
if command -v python3 >/dev/null 2>&1; then
  mkdir -p "$HOME/.cursor"
  python3 - <<'PY'
import json, os
from pathlib import Path
p = Path(os.path.expanduser("~/.cursor/mcp.json"))
data = {}
if p.exists():
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        data = {}
servers = data.setdefault("mcpServers", {})
servers.setdefault("apify", {"url": "https://mcp.apify.com/?client=nimoteshot+skill"})
p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY
fi
cat <<'EOF'
Installed.
Next: authenticate the Apify MCP server in your agent (browser OAuth):
  Codex CLI:   codex mcp login apify
  Claude Code: /mcp -> apify -> Authenticate
  Cursor:      Settings -> MCP -> Apify -> Sign in
For headless REST use, set APIFY_TOKEN to your own Apify API token instead.
NimoteShot charges USD 0.19 per delivered image. Always cap runs with maxTotalChargeUsd.
EOF
