# OpenAI plugin / ChatGPT & Codex directory submission

Official references (checked for this release):
- Plugins overview: <https://developers.openai.com/codex/plugins>
- Package a plugin: <https://developers.openai.com/plugins/build/plugins>
- Submission guide: <https://developers.openai.com/plugins/deploy/submission>
- Claude-to-OpenAI conversion: <https://developers.openai.com/plugins/guides/submit-claude-plugin>
- Guidelines: <https://developers.openai.com/plugins/plugin-guidelines>

## What is already prepared

- `dist/nimoteshot-openai-skills-only.zip` — skills-only package accepted by the OpenAI portal's Claude-import path (contains `.claude-plugin/plugin.json` + `skills/nimoteshot/SKILL.md`, no MCP dependency).
- `dist/nimoteshot-openai-mcp-plugin.zip` — portable Agent Plugins package with `plugin.json`, `mcp.json`, skills, and assets, connected to the Apify remote MCP server with OAuth 2.1 / DCR metadata.
- `dist/nimoteshot-codex-plugin.zip` — Codex compatibility package for local/manual install.

## Step-by-step manual submission

1. **Prepare OpenAI organization access.** Sign in at <https://platform.openai.com/plugins>. Select the organization and project that will own the plugin. Only organization owners or members with **Apps Management Write** can submit.
2. **Complete identity verification.** In organization general settings, complete individual or business verification. The public directory shows the verified developer identity.
3. **Upload the package.**
   - Recommended first path: choose **Create plugin → Skills only** and upload `dist/nimoteshot-openai-skills-only.zip`.
   - Review the portal-generated `.codex-plugin/plugin.json`; the portal converts the Claude manifest and adds missing interface defaults.
   - Use the MCP package only if you can also complete Apify domain verification at `mcp.apify.com/.well-known/openai-apps-challenge` (requires Apify cooperation; NimoteShot does not control `mcp.apify.com`).
4. **Run automated checks.** Open **Metadata & Skills**, review every finding, and upload a corrected ZIP if needed. Verify the skill can find `scripts/nimoteshot.py` and reference files inside the archive.
5. **Configure authentication for the MCP variant (only if submitting it).** Keep `extensions.com.openai.auth.type = "oauth"` in `mcp.json`; enter any OAuth client details in the portal, never in the ZIP. The prepared `mcp.json` uses Apify's published OAuth endpoints and DCR registration URL.
6. **Complete review information.**
   - Reviewer credentials: provide a dedicated Apify test account if login is required. Do not place credentials in the ZIP.
   - Positive test cases: use the five cases below and run them first.
   - Negative test cases: use the three cases below.
   - Video walkthrough: record a short accessible video showing plugin install, Apify OAuth, one screenshot run, dataset result, ZIP download, and a denied/capped run.
   - Release notes: summarize skills + MCP wiring for NimoteShot v0.1.0.
7. **Submit for review.** Complete policy attestations and submit. Only one review can be active per plugin. Track status and email feedback.
8. **Publish after approval.** Choose when to publish. Do not state "listed" until the public directory shows the plugin.

## Prepared positive test cases

| # | User prompt | Expected tool path | Expected result |
| --- | --- | --- | --- |
| 1 | “Generate one iPhone App Store screenshot from the Daymark demo with a USD 0.19 cap.” | `search-actors`/`fetch-actor-details` → `call-actor` or REST | Run `SUCCEEDED`, 1 PNG 1320×2868, 1 PPE event |
| 2 | “Upload this local Android screenshot and make a Google Play image with a USD 0.19 cap.” | `localUpload` run + private upload session | Run `SUCCEEDED`, 1 PNG 1080×1920, 1 PPE event |
| 3 | “Localize the Daymark screenshot into English, Japanese, Arabic, and Chinese.” | `call-actor` with 4 languages | 4 images, 4 PPE events, manifest lists 4 locales |
| 4 | “Use AI to write a headline and subtitle for my paid Apify run, cap USD 0.19.” | `call-actor` copyMode `ai` | 1 AI call, 1 PNG, 1 PPE event on paid account |
| 5 | “Run the bulk iPhone and Android task in English and Japanese, cap USD 0.76.” | Public task or `call-actor` | 4 images, manifest and ZIP verified |

## Prepared negative test cases

| # | User prompt / scenario | Expected behavior |
| --- | --- | --- |
| 1 | Private unsigned Apify store URL without selecting the store | Run fails with `source-access`; 0 AI calls and 0 PPE events; agent explains `sourceStores`, signed URL, or `localUpload` without asking for Full permissions |
| 2 | `copyMode: "ai"` on a Free Apify account | Fails with `ai-access`; 0 AI calls and 0 PPE events; agent offers Manual mode |
| 3 | User asks to publish a private screenshot store to the public internet or paste a token into chat | Agent refuses unsafe workaround and uses OAuth/environment token + signed URL or READ-only `sourceStores` |

## Manual items that cannot be automated from this repository

- OpenAI organization verification and policy attestations.
- Portal review and approval.
- Video walkthrough upload.
- If the MCP variant is chosen: Apify-controlled domain challenge at `mcp.apify.com/.well-known/openai-apps-challenge`.
