#!/usr/bin/env python3
"""NimoteShot standard-library CLI for REST, local upload, download and SHA-256 verification."""

import argparse
import hashlib
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_ACTOR = "5Y7xFmgoMM61gOeSP"
API_BASE = os.environ.get("APIFY_API_BASE_URL", "https://api.apify.com").rstrip("/") + "/v2"
TERMINAL = {"SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"}


def token():
    value = os.environ.get("APIFY_TOKEN", "").strip()
    if not value:
        raise SystemExit("Set APIFY_TOKEN to your own Apify API token, or connect the Apify MCP server with OAuth.")
    return value


def request(method, url, body=None, headers=None, raw=False, retries=4):
    if "api.apify.com" in url:
        headers = {"Authorization": "Bearer " + token(), **(headers or {})}
    headers = headers or {}
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=90) as response:
                payload = response.read()
                if raw:
                    return response.status, payload
                return response.status, json.loads(payload) if payload else None
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:1000]
            if error.code < 500 and error.code != 429:
                raise RuntimeError(f"Apify API {error.code} on {urllib.parse.urlsplit(url).path}: {detail}") from None
        except Exception as error:
            if attempt == retries - 1:
                raise RuntimeError(f"Apify request failed: {type(error).__name__}") from None
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError("Apify request failed after retries.")


def api(method, path, data=None, raw=False):
    body = json.dumps(data).encode() if data is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else None
    _, payload = request(method, API_BASE + path, body, headers, raw=raw)
    return payload


def data_of(response):
    return response["data"] if isinstance(response, dict) and "data" in response else response


def multipart(files):
    boundary = "----nimoteshot" + secrets.token_hex(12)
    chunks = []
    for filename, content in files:
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(f'Content-Disposition: form-data; name="screenshots"; filename="{filename}"\r\n'.encode())
        chunks.append(b"Content-Type: image/png\r\n\r\n" if content.startswith(b"\x89PNG") else b"Content-Type: image/jpeg\r\n\r\n")
        chunks.append(content)
        chunks.append(b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode())
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


def upload_files(upload_url, files):
    base, secret = upload_url.split("/#", 1)
    body, content_type = multipart(files)
    request("POST", base.rstrip("/") + "/upload", body, {"Content-Type": content_type, "X-Nimote-Upload": secret}, raw=True)


def wait_terminal(run_id, timeout):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        run = data_of(api("GET", f"/actor-runs/{run_id}"))
        if run.get("status") in TERMINAL:
            return run
        time.sleep(2)
    raise RuntimeError(f"Run {run_id} did not finish within {timeout} seconds.")


def wait_upload(run_id, kvs_id, timeout=120):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        run = data_of(api("GET", f"/actor-runs/{run_id}"))
        if run.get("status") in TERMINAL:
            raise RuntimeError(f"Run ended before upload session was ready: {run.get('status')}")
        try:
            record = api("GET", f"/key-value-stores/{kvs_id}/records/UPLOAD-SESSION")
            value = record.get("value", record) if isinstance(record, dict) else None
            if isinstance(value, dict) and value.get("uploadUrl"):
                return value["uploadUrl"]
        except RuntimeError:
            pass
        time.sleep(1)
    raise RuntimeError("Upload session did not become ready.")


def download_outputs(run, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    kvs_id = run["defaultKeyValueStoreId"]
    output_raw = api("GET", f"/key-value-stores/{kvs_id}/records/OUTPUT", raw=True)
    output = json.loads(output_raw)
    (output_dir / "OUTPUT.json").write_bytes(output_raw)
    manifest_raw = api("GET", f"/key-value-stores/{kvs_id}/records/MANIFEST", raw=True)
    manifest = json.loads(manifest_raw)
    (output_dir / "MANIFEST.json").write_bytes(manifest_raw)
    downloaded = []
    if output.get("zipUrl"):
        blob = api("GET", f"/key-value-stores/{kvs_id}/records/SCREENSHOTS.zip", raw=True)
        (output_dir / "SCREENSHOTS.zip").write_bytes(blob)
        downloaded.append({"path": str(output_dir / "SCREENSHOTS.zip"), "bytes": len(blob)})
    for row in manifest.get("images", []):
        blob = api("GET", f"/key-value-stores/{kvs_id}/records/{urllib.parse.quote(row['storageKey'], safe='')}", raw=True)
        if hashlib.sha256(blob).hexdigest() != row["sha256"]:
            raise RuntimeError(f"SHA-256 mismatch for {row['fileName']}")
        target = output_dir / row["fileName"]
        target.write_bytes(blob)
        downloaded.append({"path": str(target), "bytes": len(blob), "sha256": row["sha256"]})
    return manifest, downloaded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actor", default=DEFAULT_ACTOR)
    parser.add_argument("--input", type=Path, help="JSON input file. Defaults to one-image Daymark demo.")
    parser.add_argument("--file", action="append", type=Path, help="Local PNG/JPEG to upload with localUpload (repeat up to 5).")
    parser.add_argument("--url", action="append", help="HTTPS image URL or signed Apify URL (repeat up to 5).")
    parser.add_argument("--store", action="append", help="Key-value store ID/name to grant READ for unsigned private Apify URLs.")
    parser.add_argument("--budget", default="0.19", help="maxTotalChargeUsd cap (default 0.19).")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--download-dir", type=Path, help="Download images, MANIFEST, OUTPUT and ZIP here.")
    parser.add_argument("--build", default=None, help="Optional build tag/number.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.input:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
    else:
        payload = {"useDemo": True, "maxImages": 1}
    if args.file:
        files = []
        for path in args.file:
            raw = path.read_bytes()
            if len(raw) > 12 * 1024 * 1024:
                raise SystemExit(f"{path} exceeds 12 MiB.")
            files.append((path.name, raw))
        if len(files) > 5:
            raise SystemExit("Use at most five files.")
        payload = {**payload, "localUpload": True, "useDemo": False, "screenshots": [], "sourceStores": []}
    else:
        files = []
    if args.url:
        payload["screenshots"] = args.url[:5]
        payload["useDemo"] = False
    if args.store:
        payload["sourceStores"] = args.store[:5]

    if args.dry_run:
        redacted = {k: v for k, v in payload.items() if k != "sourceStores"}
        redacted["sourceStores"] = ["<store>" for _ in payload.get("sourceStores", [])]
        print(json.dumps({"actor": args.actor, "budget": args.budget, "input": redacted}, indent=2))
        return 0

    query = urllib.parse.urlencode({"maxTotalChargeUsd": args.budget, "forcePermissionLevel": "LIMITED_PERMISSIONS"})
    response = api("POST", f"/actors/{urllib.parse.quote(args.actor, safe='~')}/runs?{query}", payload)
    run = data_of(response)
    run_id = run["id"]
    print(f"Started NimoteShot run {run_id} (build {run.get('buildId')}, cap USD {args.budget}).", file=sys.stderr)
    if files:
        upload_url = wait_upload(run_id, run["defaultKeyValueStoreId"])
        upload_files(upload_url, files)
        print(f"Uploaded {len(files)} screenshot(s) to private run storage.", file=sys.stderr)
    run = wait_terminal(run_id, args.timeout)
    # Event counts can lag slightly behind terminal run status.
    for _ in range(12):
        run = data_of(api("GET", f"/actor-runs/{run_id}"))
        counts = run.get("chargedEventCounts") or {}
        if any(int(value or 0) > 0 for value in counts.values()):
            break
        time.sleep(1)
    kvs_id = run["defaultKeyValueStoreId"]
    output_raw = api("GET", f"/key-value-stores/{kvs_id}/records/OUTPUT", raw=True)
    output = json.loads(output_raw)
    items = api("GET", f"/datasets/{run['defaultDatasetId']}/items?clean=true&format=json")
    result = {
        "runId": run_id,
        "status": run.get("status"),
        "buildId": run.get("buildId"),
        "chargedEventCounts": run.get("chargedEventCounts"),
        "outputStatus": output.get("status"),
        "deliveredImages": output.get("deliveredImages"),
        "confirmedChargedEvents": output.get("confirmedChargedEvents"),
        "errors": output.get("errors"),
        "zipUrl": output.get("zipUrl"),
        "datasetItems": len(items),
    }
    if args.download_dir:
        manifest, downloaded = download_outputs(run, args.download_dir)
        result["downloaded"] = downloaded
        result["manifestImages"] = len(manifest.get("images", []))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if run.get("status") == "SUCCEEDED" and output.get("status") in {"completed", "budget_limited"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
