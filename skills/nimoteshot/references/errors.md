# Troubleshooting

- **`source-access` / `insufficient-permissions`**: The Actor is on Limited permissions and cannot read an unselected private key-value store. Add the exact store ID/name to `sourceStores` (READ-only), use a fresh signed record URL, or use `localUpload: true`. Do not switch the Actor to Full permissions and do not make storage public.
- **`ai-access`**: AI copy requires a paid Apify plan. Use `copyMode: "manual"` on free plans or run the AI task with a paying account.
- **`upload-storage`**: Set Apify account **General resource access** to **Restricted**, keep Limited permissions, and start a new run.
- **`upload-timeout`**: The one-time upload link expired. Start a new run and open the new upload link.
- **`source-http`, `source-dns`, `invalid-source-url`**: Use a direct HTTPS PNG/JPEG URL. Localhost, private IPs, credentials in URLs, and non-HTTPS URLs are blocked.
- **`invalid-image`**: Use a still PNG/JPEG within 12 MiB, 12 megapixels, 5000 px max side, and 256 px min side.
- **`ai-timeout`**: Retry or set `allowManualFallback: true`.
- **`reconciliation_required`**: Do not retry billing automatically. Report the run ID and open a support issue.
