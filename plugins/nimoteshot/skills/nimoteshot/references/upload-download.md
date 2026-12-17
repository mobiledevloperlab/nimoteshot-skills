# Upload, signed URLs, and downloads

## 1. Run `localUpload` with the bundled CLI

```bash
export APIFY_TOKEN="<user token>"
python skills/nimoteshot/scripts/nimoteshot.py \
  --file screenshot-1.png --file screenshot-2.jpg \
  --input examples/bulk.json \
  --budget 0.38 \
  --download-dir ./out
```

The script starts the Actor with `localUpload: true`, reads the one-time `uploadUrl` from the run's `UPLOAD-SESSION` record, POSTs files to `/upload` with the `X-Nimote-Upload` header, then polls until completion and downloads `SCREENSHOTS.zip`, `MANIFEST`, and each `SCREENSHOT-*` record.

## 2. Manual REST localUpload flow

1. `POST /v2/actors/nimoteshot~apify-nimoteshot/runs?maxTotalChargeUsd=0.19&forcePermissionLevel=LIMITED_PERMISSIONS` with `{"localUpload":true,"useDemo":false,"maxImages":1}`.
2. Poll `GET /v2/actor-runs/{runId}` and/or `GET /v2/key-value-stores/{defaultKeyValueStoreId}/records/UPLOAD-SESSION` until `uploadUrl` is present.
3. Split `uploadUrl` at `/#`: the part before is the HTTPS base and the part after is the one-time secret. Do not log it.
4. POST multipart form data to `<base>/upload` with header `X-Nimote-Upload: <secret>` and field name `screenshots`. Up to five PNG/JPEG files, each ≤12 MiB.
5. Poll the run until terminal; read `OUTPUT`, `MANIFEST`, dataset, and KV records.

## 3. Private Apify store with unsigned URL

Use `sourceStores` so Apify expands the limited-permission runtime token with READ on exactly that store:

```json
{
  "useDemo": false,
  "screenshots": ["https://api.apify.com/v2/key-value-stores/STORE_ID/records/capture.png"],
  "sourceStores": ["STORE_ID"],
  "maxImages": 1
}
```

## 4. Signed Apify record URL

In Console open **Storage → Key-value stores → record → Actions → copy signed link**, or with Apify client call `get_record_public_url('capture.png')`. Pass that URL in `screenshots` with no `sourceStores`. Signed URLs are fetched without Authorization.

## 5. Download outputs

Authenticated API:

```bash
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://api.apify.com/v2/key-value-stores/$KVS_ID/records/SCREENSHOTS.zip" \
  --output SCREENSHOTS.zip
```

Signed output share link (no token needed, stays private until link generated):

```python
from apify_client import ApifyClient
client = ApifyClient(token)
url = client.key_value_store(kvs_id).get_record_public_url("SCREENSHOTS.zip")
```

Never change storage `generalAccess` to public just to download a file.
