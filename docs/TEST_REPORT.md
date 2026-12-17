# NimoteShot Skills real test report

Date: 2026-12-17 UTC. Actor: `nimoteshot/apify-nimoteshot` (`5Y7xFmgoMM61gOeSP`), production build tested: `0.1.26` / `xmW8HscBsuoeGvjfm`, `LIMITED_PERMISSIONS`, USD 0.19 per delivered image.

## Installation tests

- `npx --yes skills@latest add mobiledevloperlab/nimoteshot-skills --list` found one skill: `nimoteshot`.
- `npx --yes skills@latest add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g -a claude-code -a codex -a cursor --copy -y` in a clean temporary HOME installed to `~/.agents/skills/nimoteshot` and `~/.claude/skills/nimoteshot`.
- `install.sh` in a clean temporary HOME installed the skills, wrote Codex MCP config `[mcp_servers.apify]`, and wrote Cursor `~/.cursor/mcp.json`.
- `codex plugin marketplace add mobiledevloperlab/nimoteshot-skills` succeeded.
- `codex plugin add nimoteshot@nimoteshot-plugins` installed `nimoteshot` v0.1.0 from the public repo marketplaces.
- `codex mcp add apify --url "https://mcp.apify.com/?client=nimoteshot+skill"` succeeded and `codex mcp get apify` reported streamable HTTP transport.
- `npx skills find nimoteshot` returned `No skills found for "nimoteshot"` at test time: the repo is directly installable, but Skills.sh registry search has not indexed it yet.

## End-to-end delivery tests

| Path | Run ID | Result |
| --- | --- | --- |
| Standard-library CLI local file upload (`--file` + `--download-dir`) | `ag4B469FhXNINZAoo` | `SUCCEEDED`, 1 PNG + ZIP, 1 `screenshot-generated` event, downloaded PNG SHA-256 verified |
| CLI AI copy (`examples/ai-copy.json`) | `UnSmAKZZt6Q3ng5Fg` | `SUCCEEDED`, 1 DeepSeek Flash call, 1 event, PNG + ZIP downloaded |
| Apify MCP `call-actor` | `nkdcGxzmiivGf7QJo` | `SUCCEEDED`, dataset and KV `OUTPUT` read through MCP, 1 event |
| Apify MCP `call-actor-task` (public iPhone task) | `WSqNNJnEqrqP8dS9b` | `SUCCEEDED`, 1 event, 1 PNG + ZIP |

## Public Apify Tasks

| Task | Task ID | Run ID | Events |
| --- | --- | --- | ---: |
| iphone-app-store-screenshot-generator | `l54NoLlzq2iQl0Ey6` | `LGBCL658ycgcWyt0Q` | 1 |
| android-google-play-screenshot-generator | `9OqKLAG6IiPFwhJJL` | `d06cxktJrEhihSvbV` | 1 |
| ipad-app-store-screenshot-generator | `BdXmhd7jK52hOzoLA` | `R1ChWaHegNWyepujY` | 1 |
| multilingual-app-screenshot-localizer | `o7P6m9IyvMVWmSAiw` | `e4oo1jDX12BO1M3uf` | 4 |
| ai-app-screenshot-copy-generator | `s5RZmnvT5dAUIfC8s` | `lO3Qz2MDGuFwhftKK` | 1 + 1 AI call |
| bulk-app-screenshot-generator | `Cw20f3jhYgmBCR1uM` | `Rh91rehbGEFPqutT1` | 4 |

All six runs verified Dataset, Manifest, KV, PNG dimensions/ICC, SHA-256 and ZIP via the Actor's checker. Owner self-runs record event counts but `accountedChargedEventCounts=0`; they are not external revenue.

## Discovery audit

25 real search intents were tested through the universal Apify MCP `search-actors` tool (top 30 checked per query). NimoteShot was found in 0/25 during the test window, both before and after listing optimization; direct `fetch-actor-details` and direct invocation worked. Details live in the main private repository report and do not claim rankings or listings that did not occur.

## Not yet submitted / human review

- Anthropic Claude Code directory submission (requires paid claude.ai plan at <https://claude.ai/directory/manage>).
- OpenAI universal plugin directory submission (identity verification, ZIP upload, video walkthrough, review; MCP variant also requires Apify domain verification).
- Skills.sh public search indexing.
