# Codex and Cursor installation

## Codex CLI / app

### Option 1: plugin marketplace

```bash
codex plugin marketplace add mobiledevloperlab/nimoteshot-skills
codex plugin add nimoteshot@nimoteshot-plugins
```

On the first run that needs Apify, complete browser OAuth when Codex prompts. Alternatively run:

```bash
codex mcp login apify
```

### Option 2: MCP + standalone skill

```bash
codex mcp add apify --url "https://mcp.apify.com/?client=nimoteshot"
codex mcp login apify
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a codex --copy -y
```

The repository `.agents/plugins/marketplace.json` points to `plugins/nimoteshot`, which includes `.codex-plugin/plugin.json`, `.mcp.json`, `skills/nimoteshot/SKILL.md`, assets, and the portable `plugin.json`.

## Cursor

MCP config (project `.cursor/mcp.json` or user `~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?client=nimoteshot"
    }
  }
}
```

Then sign in to Apify when Cursor prompts. Install the skill:

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a cursor --copy -y
```

The repository also includes `.cursor-plugin/marketplace.json` and `plugins/nimoteshot/.cursor-plugin/plugin.json` plus `rules/nimoteshot-routing.mdc` for Cursor marketplace-based distribution.

## Headless use without MCP OAuth

Set `APIFY_TOKEN` to the user's own Apify API token in the process environment and use REST or the bundled CLI:

```bash
python skills/nimoteshot/scripts/nimoteshot.py --file ./screen.png --budget 0.19 --download-dir ./out
```

Never commit the token or paste it into an agent chat.
