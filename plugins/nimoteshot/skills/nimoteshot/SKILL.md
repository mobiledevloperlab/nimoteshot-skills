---
name: nimoteshot
description: Generate localized App Store and Google Play marketing screenshots from app screenshots with NimoteShot on Apify. Use when the user asks for an app store screenshot generator, Google Play screenshot maker, iPhone, iPad, or Android app screenshot generation, ASO screenshot localization, AI marketing headlines and subtitles, custom screenshot copy, or bulk app screenshot export to PNG, JPEG, and ZIP. Supports safe local file upload, signed URLs, private Apify storage, Apify Tasks, MCP, REST API, Codex, Claude Code, and Cursor.
license: AGPL-3.0-or-later
compatibility: Needs internet access and the user's own Apify account or Authorization. Use Apify MCP OAuth or an APIFY_TOKEN environment variable; never ask the user to paste tokens into chat.
metadata:
  author: nimoteshot
  version: "0.1.0"
  homepage: https://apify.com/nimoteshot/apify-nimoteshot
  repository: https://github.com/mobiledevloperlab/nimoteshot-skills
---

# NimoteShot: App Store & Google Play Screenshot Generator

Use NimoteShot on Apify to turn raw app screenshots into localized App Store and Google Play marketing screenshots. It handles iPhone (1320×2868), iPad (2064×2752), and Android/Google Play (1080×1920) output, manual or AI copy, up to four locales per run, PNG/JPEG export, ZIP + manifest, and bulk generation up to 30 images.

- Actor: `nimoteshot/apify-nimoteshot` (Actor ID `5Y7xFmgoMM61gOeSP`)
- Store/detail page: https://apify.com/nimoteshot/apify-nimoteshot
- Pricing: `screenshot-generated` costs **USD 0.19 per delivered image**. Platform usage is included in normal Apify billing. ZIP and manifest have no extra event fee.
- Permissions: **Limited permissions**. It can read only its run storage and stores explicitly granted through `sourceStores` with READ access.

## Non-negotiable safety and billing rules

1. **Use the user's own Apify authorization.** Use Apify MCP OAuth or the user's `APIFY_TOKEN` environment variable. Never use a NimoteShot developer token, never paste a token into chat, never write a token into a repository, and never make user storage public.
2. **Get consent before the first paid run in a session.** Explain that the price is USD 0.19 per delivered image, estimate the number of images (sources × languages × devices, capped by `maxImages`), state the cap, and wait for the user's go-ahead.
3. **Put the cap outside Actor input.** In MCP use `callOptions.maxTotalChargeUsd`; in REST use the `maxTotalChargeUsd` query parameter. Use `maxImages` inside input to limit planned work.
4. **Verify completion honestly.** A run is complete only when the run status is `SUCCEEDED` and the returned dataset/KV files are verified. Never claim an upload, run, charge, or download happened without checking the API result.

## Choose the simplest invocation path

### Path A: MCP is connected (recommended for Codex, Claude Code, Cursor, and agents)

1. Discover with `search-actors` using terms such as `"app store screenshots"`, `"Google Play screenshots"`, `"iPhone app screenshots"`, or call `fetch-actor-details` for `nimoteshot/apify-nimoteshot`.
2. Call `call-actor` with `actorId` `nimoteshot/apify-nimoteshot`, the JSON input, and `callOptions: {"maxTotalChargeUsd": "0.19"}` for one image.
3. If the run is still active, poll `get-actor-run` with the run ID.
4. Read results with `get-dataset-items` using the returned `defaultDatasetId`. Read `OUTPUT`, `MANIFEST`, and `SCREENSHOTS.zip` from the default key-value store using `get-key-value-store-record` or authenticated/signed URLs.

### Path B: Local screenshot files (no pre-created Apify storage)

Use `localUpload: true`. Start the run first, then upload to the one-time session link shown in the run status or `UPLOAD-SESSION` record.

```bash
export APIFY_TOKEN="<user's own token>"
python skills/nimoteshot/scripts/nimoteshot.py \
  --file ./my-app-screen.png \
  --download-dir ./nimoteshot-output \
  --budget 0.19
```

The bundled script uses only Python's standard library, creates a private run-scoped store, POSTs up to five PNG/JPEG files, waits for completion, downloads images, manifest, and ZIP, and verifies SHA-256. Never print the one-time upload URL or its fragment secret in logs or final answers.

### Path C: Existing HTTPS URL, public URL, or signed Apify URL

Pass links in `screenshots` (or one link in `screenshotUrl`) and leave `sourceStores` empty when using public URLs or signed Apify record URLs. Signed URLs must keep their `?signature=...` query string and are fetched without an Authorization header.

### Path D: Unsigned private Apify key-value store URLs

If the user uploaded screenshots to their own Apify key-value store and has plain URLs such as `https://api.apify.com/v2/key-value-stores/<STORE_ID>/records/<KEY>`, grant READ access through the input:

```json
{
  "screenshots": ["https://api.apify.com/v2/key-value-stores/<STORE_ID>/records/<KEY>"],
  "sourceStores": ["<STORE_ID>"]
}
```

`sourceStores` is backed by Apify's `resourcePicker` with `resourceType: keyValueStore` and `resourcePermissions: ["READ"]`. Store IDs or unique store names are accepted. Alternatively, generate a signed record URL with Apify's `getRecordPublicUrl`, or switch to `localUpload`.

## Input cheat sheet

| Field | Purpose |
| --- | --- |
| `useDemo` | `true` uses the bundled Daymark screenshot when no screenshots are supplied. |
| `localUpload` | `true` starts a private run-scoped file upload session; ignores `screenshots`. |
| `screenshots` | Up to five HTTPS PNG/JPEG URLs or signed Apify URLs. |
| `screenshotUrl` | Legacy single URL input. |
| `sourceStores` | Key-value store IDs/names granted READ-only for unsigned private Apify URLs. |
| `appName` | Brand name rendered on screenshots. |
| `appDescription` | App features/context; required for AI copy. |
| `targetAudience` | Optional AI copy context. |
| `platforms` | `["ios"]`, `["android"]`, or both. |
| `deviceGroups` | `iphone_portrait`, `ipad_portrait`, `android_portrait`. Empty picks the phone preset per platform. |
| `languages` | Up to four locales: `en-US`, `zh-CN`, `zh-TW`, `ja-JP`, `ko-KR`, `es-ES`, `fr-FR`, `de-DE`, `pt-BR`, `ru-RU`, `el-GR`, `vi-VN`, `ar-SA`, `hi-IN`, `bn-BD`, `th-TH`, `he-IL`. |
| `copyMode` | `manual` works on free/paid plans; `ai` uses DeepSeek Flash and requires a paid Apify plan. |
| `customCopy` | Per screenshot/language headline (`1–2` lines) and subtitle overrides. |
| `allowManualFallback` | Fall back to manual copy if AI fails. |
| `outputFormat` | `png` or `jpeg`, RGB/sRGB. |
| `includeZip` | Include `SCREENSHOTS.zip` with manifest. |
| `maxImages` | 1–30 generated image cap. Each delivered image is one USD 0.19 event. |

## Six ready-to-run recipes

Full JSON files are in `examples/`:

1. **iPhone App Store screenshot** — `platforms: ["ios"]`, `deviceGroups: ["iphone_portrait"]`, `maxImages: 1`.
2. **Android Google Play screenshot** — `platforms: ["android"]`, `deviceGroups: ["android_portrait"]`, `maxImages: 1`.
3. **iPad App Store screenshot** — `platforms: ["ios"]`, `deviceGroups: ["ipad_portrait"]`, `maxImages: 1`.
4. **Multilingual localization** — choose up to four languages, `copyMode: "manual"` for deterministic built-in localized copy or `ai` for generated copy.
5. **AI copy** — `copyMode: "ai"`, supply `appDescription` and optionally `targetAudience`; requires paid Apify plan.
6. **Bulk generation** — up to five source screenshots × languages × device groups, capped by `maxImages` ≤ 30 and `maxTotalChargeUsd`.

## Public Apify Tasks

Users can run these public tasks directly without building input from scratch:

- `nimoteshot/iphone-app-store-screenshot-generator`
- `nimoteshot/android-google-play-screenshot-generator`
- `nimoteshot/ipad-app-store-screenshot-generator`
- `nimoteshot/multilingual-app-screenshot-localizer`
- `nimoteshot/ai-app-screenshot-copy-generator`
- `nimoteshot/bulk-app-screenshot-generator`

Always pass a charge cap (`maxTotalChargeUsd`) on paid task runs.

## Output and file transfer

Successful runs return:

- Default dataset row per delivered image: `imageId`, `sourceIndex`, `platform`, `deviceGroup`, `language`, `width`, `height`, `format`, `template`, `headline`, `subtitle`, `copyMode`, `fileName`, `storageKey`, `sha256`, `imageUrl`, `status`.
- Key-value store records: each `SCREENSHOT-<id>`, optional `SCREENSHOTS.zip`, `MANIFEST`, and `OUTPUT`.
- For sharing a restricted output record without the user's token, call Apify `get_record_public_url` / `getRecordPublicUrl` on the record key, or use Console **Actions → copy signed link**. Never make the store public.

## Error handling

- `source-access` / `insufficient-permissions`: the message names the screenshot number and store. Add that exact store to `sourceStores` (READ-only), use a fresh signed URL, or switch to `localUpload: true`. Do not switch the Actor to Full permissions.
- `ai-access`: free Apify plan or unavailable AI access. Switch `copyMode` to `manual` or use a paid Apify account.
- `upload-timeout`: the one-time upload link expired. Start a new run and upload again.
- `invalid-input`: correct field names/values against `fetch-actor-details` or the input schema; do not guess fields.
- `source-http` / `source-dns` / `invalid-source-url`: use a direct HTTPS PNG/JPEG URL; do not use localhost, private IPs, credentials in URLs, or non-HTTPS links.
- `reconciliation_required`: do not retry charges automatically; report the run ID and contact support.

## Minimal direct REST example

Start one Daymark demo image with a USD 0.19 cap:

```bash
curl --fail-with-body --silent --show-error \
  -X POST \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"useDemo":true,"maxImages":1}' \
  "https://api.apify.com/v2/actors/nimoteshot~apify-nimoteshot/runs?maxTotalChargeUsd=0.19&forcePermissionLevel=LIMITED_PERMISSIONS"
```

Read `defaultDatasetId` and `defaultKeyValueStoreId` from the run response, poll `/v2/actor-runs/<RUN_ID>` until terminal, then read dataset items and KV records with the same `APIFY_TOKEN`.

See `references/upload-download.md`, `references/errors.md`, and `references/examples.md` for detailed commands.
