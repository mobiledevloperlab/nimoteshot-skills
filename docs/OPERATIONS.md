# NimoteShot agent growth operations

These are recommendations, not predictions or claims of current users/revenue.

## Weekly discovery audit

1. Run the `search-actors` query suite (at least 20 real user intents) through the universal Apify MCP endpoint.
2. Record top-5/top-10/any-rank presence for `nimoteshot/apify-nimoteshot` and keep the raw result JSON.
3. Compare new queries around product changes (for example App Store screenshot sizes, ASO localization, AI headlines, bulk export).
4. Update README/description/input descriptions only with truthful capabilities, then re-measure and keep a changelog.

## Distribution cadence

- Keep the Apify Store metadata, README, schema descriptions, and six public tasks aligned with actual features.
- Test each release with the standard-library CLI and one REST run using a USD 0.19 cap.
- Keep `nimoteshot-skills` version bumped when plugin metadata or SKILL instructions change; push tags for Claude/Codex compatibility.
- After approval/listing on OpenAI, Claude, or Skills.sh, update the report with the actual public URL and date.

## Commercial guardrails

- Keep Actor `LIMITED_PERMISSIONS`, hidden source, private backend repository, and USD 0.19 per-image PPE unchanged.
- Never add a developer token fallback or public storage workaround.
- Review Apify Actor quality score, Store search rank, task runs, and PPE event counts. Owner self-tests show `accountedChargedEventCounts=0`; do not count them as external revenue.
