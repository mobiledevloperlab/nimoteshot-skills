# Claude Code plugin marketplace

Official references checked for this release:
- Marketplaces: <https://code.claude.com/docs/en/plugin-marketplaces>
- Publish and distribute: <https://code.claude.com/docs/en/plugins/publish>
- Manifest reference: <https://code.claude.com/docs/en/plugins/manifest-reference>

## Install from the public repository marketplace

Users can install immediately without Anthropic review:

```text
/plugin marketplace add mobiledevloperlab/nimoteshot-skills
/plugin install nimoteshot@nimoteshot-skills
```

CLI equivalent:

```bash
claude plugin marketplace add mobiledevloperlab/nimoteshot-skills
claude plugin install nimoteshot@nimoteshot-skills
```

Then run `/mcp`, select the plugin's `apify` server, choose **Enable**, and complete Apify OAuth in the browser. The plugin bundles the `nimoteshot` skill and an MCP config pointing at `https://mcp.apify.com` with no embedded token.

## Local validation before submission

```bash
claude plugin validate ./plugins/nimoteshot --strict
claude plugin validate . --strict
```

The repository also includes `dist/nimoteshot-claude-plugin.zip`.

## Submit to Anthropic's public directory (manual)

1. Confirm the account has a paid claude.ai plan (Pro, Max, or Ultra; on Team/Enterprise an Owner submits).
2. Run `claude plugin validate ./plugins/nimoteshot --strict` and fix any warnings.
3. Review the plugin pre-submission checklist at <https://claude.com/docs/plugins/pre-submission-checklist>.
4. Open <https://claude.ai/directory/manage> and follow **Submit a plugin** at <https://claude.com/docs/plugins/submit>.
5. Provide the public repository URL, support URL, privacy policy URL, and terms URL from `plugins/nimoteshot/.claude-plugin/plugin.json`.
6. Wait for Anthropic review. Do not claim directory listing until it is publicly visible.

The official `claude-plugins-official` marketplace does not accept submissions through the directory portal; submit through the developer portal above.
