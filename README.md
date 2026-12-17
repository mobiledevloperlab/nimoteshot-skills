# NimoteShot Skills — App Store & Google Play Screenshot Generator for AI Agents

[![Apify Actor](https://img.shields.io/badge/Apify-nimoteshot%2Fapify--nimoteshot-00A5FF)](https://apify.com/nimoteshot/apify-nimoteshot)
[![License](https://img.shields.io/badge/license-AGPL--3.0--or--later-blue)](LICENSE)

Give Codex, Claude Code, Cursor, or any Agent Skills / MCP client the ability to generate localized App Store and Google Play marketing screenshots through the public NimoteShot Actor on Apify.

- Actor: [`nimoteshot/apify-nimoteshot`](https://apify.com/nimoteshot/apify-nimoteshot)
- Pricing: **USD 0.19 per delivered image** via Apify PPE; normal Apify platform usage also applies.
- Authorization: **your own Apify account** through MCP OAuth or `APIFY_TOKEN`. No developer token is embedded.
- Permissions: Actor runs with **Limited permissions**; only the run's own storage or explicitly selected `sourceStores` receive READ access.

## One-click install

### macOS / Linux

```bash
curl -fsSL https://raw.githubusercontent.com/mobiledevloperlab/nimoteshot-skills/main/install.sh | bash
```

### Windows PowerShell

```powershell
irm https://raw.githubusercontent.com/mobiledevloperlab/nimoteshot-skills/main/install.ps1 | iex
```

The installer adds the `nimoteshot` Agent Skill for Claude Code, Codex, and Cursor using the open skills CLI, adds the Apify MCP server to Codex when available, and prints the one browser sign-in step. You can also use the skills CLI directly:

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a claude-code -a codex -a cursor --copy -y
```

## Agent setup

### Claude Code

```bash
claude plugin marketplace add mobiledevloperlab/nimoteshot-skills
claude plugin install nimoteshot@nimoteshot-skills
```

Then enable/authenticate the `apify` MCP server once in Claude Code (`/mcp`). Or install the standalone skill and use your own MCP configuration:

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a claude-code --copy -y
```

### Codex app / CLI

```bash
codex plugin marketplace add mobiledevloperlab/nimoteshot-skills
codex plugin add nimoteshot@nimoteshot-plugins
```

Or add MCP directly and install the skill:

```bash
codex mcp add apify --url "https://mcp.apify.com/?client=nimoteshot"
codex mcp login apify   # browser OAuth, run once
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a codex --copy -y
```

### Cursor

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a cursor --copy -y
```

Add this remote MCP server in Cursor settings or `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?client=nimoteshot"
    }
  }
}
```

Approve the browser OAuth sign-in when Cursor connects.

### Any MCP client

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

Keep the token in a secret manager or environment variable, not in a committed file.

## Simplest invocation

Ask the agent in plain language:

> Generate one localized iPhone App Store screenshot for Daymark with AI copy, cap the run at USD 0.19, and return the PNG and ZIP download links.

Or run the bundled standard-library CLI (uses `APIFY_TOKEN`, uploads a local file through the private run-scoped session, downloads and verifies outputs):

```bash
export APIFY_TOKEN="<your own Apify token>"
python skills/nimoteshot/scripts/nimoteshot.py \
  --file ./app-screen.png \
  --download-dir ./out \
  --budget 0.19
```

Demo only:

```bash
python skills/nimoteshot/scripts/nimoteshot.py --budget 0.19 --download-dir ./out
```

## Public Apify Tasks

- [iPhone App Store Screenshot Generator](https://apify.com/nimoteshot/apify-nimoteshot/examples/iphone-app-store-screenshot-generator)
- [Android Google Play Screenshot Generator](https://apify.com/nimoteshot/apify-nimoteshot/examples/android-google-play-screenshot-generator)
- [iPad App Store Screenshot Generator](https://apify.com/nimoteshot/apify-nimoteshot/examples/ipad-app-store-screenshot-generator)
- [Multilingual App Screenshot Localizer](https://apify.com/nimoteshot/apify-nimoteshot/examples/multilingual-app-screenshot-localizer)
- [AI App Screenshot Copy Generator](https://apify.com/nimoteshot/apify-nimoteshot/examples/ai-app-screenshot-copy-generator)
- [Bulk App Screenshot Generator](https://apify.com/nimoteshot/apify-nimoteshot/examples/bulk-app-screenshot-generator)

## Repository layout

```text
skills/nimoteshot/SKILL.md        Standard Agent Skill for skills CLI / skills.sh
plugins/nimoteshot/               Claude Code, Codex, Cursor, and portable plugin
.claude-plugin/marketplace.json   Claude Code marketplace
.agents/plugins/marketplace.json  Codex / ChatGPT plugin marketplace
.cursor-plugin/marketplace.json   Cursor plugin marketplace
examples/                         Copy-ready JSON inputs
docs/                             Distribution checklists and submission tutorials
dist/                             Ready-to-upload OpenAI/Codex/Claude plugin archives
```

## Upload and download options

1. **Local files:** `localUpload: true` + one-time run upload session. No storage picker.
2. **Signed Apify URL:** copy a signed record link in Apify Storage; no store selection.
3. **Private unsigned Apify URL:** pass the store ID/name in `sourceStores`; Apify grants READ only to that store.
4. **Public HTTPS URL:** pass directly in `screenshots`.

Outputs: default Dataset rows, `SCREENSHOT-*` files, `MANIFEST`, `OUTPUT`, and `SCREENSHOTS.zip`. Download with the user's Apify token or a signed record URL from Apify `get_record_public_url`.

## Links

- [Apify Actor](https://apify.com/nimoteshot/apify-nimoteshot)
- [Agent Skills spec](https://agentskills.io/specification)
- [Apify MCP docs](https://docs.apify.com/mcp)
- [Distribution checklist](docs/DISTRIBUTION_CHECKLIST.md)
- [OpenAI plugin submission tutorial](docs/OPENAI_PLUGIN_SUBMISSION.md)
- [Claude Code marketplace guide](docs/CLAUDE_CODE_MARKETPLACE.md)
- [Skills.sh guide](docs/SKILLS_SH.md)
- [Privacy](docs/PRIVACY.md) · [Terms](docs/TERMS.md) · [Issues](https://github.com/mobiledevloperlab/nimoteshot-skills/issues)
