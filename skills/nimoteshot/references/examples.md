# Examples

See the repository `examples/` directory for copy-ready JSON:

- `examples/demo-iphone.json` — default Daymark iPhone screenshot.
- `examples/android-google-play.json` — Android 1080×1920 Google Play screenshot.
- `examples/ipad-app-store.json` — iPad 2064×2752 screenshot.
- `examples/multilingual.json` — English, Japanese, Arabic, Chinese localization.
- `examples/ai-copy.json` — DeepSeek Flash AI headline/subtitle generation.
- `examples/bulk.json` — iPhone + Android in two languages.
- `examples/private-store.json` — unsigned private Apify store with `sourceStores`.
- `examples/local-upload.json` — private run-scoped upload session.

Minimal MCP `call-actor` arguments:

```json
{
  "actorId": "nimoteshot/apify-nimoteshot",
  "input": {"useDemo": true, "maxImages": 1},
  "callOptions": {"maxTotalChargeUsd": "0.19"}
}
```
