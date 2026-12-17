#!/usr/bin/env python3
"""Async CLI wrapper for ToAPIs image generation (default: gemini-nano-banana-3-official).

Reads TOAPIS_API_KEY from environment or --env-file (never logs or hardcodes secrets).
Uploads local reference images via POST /v1/uploads/images, submits POST /v1/images/generations,
polls GET /v1/images/generations/{task_id}, and downloads the completed image.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

BASE = "https://toapis.com/v1"


def load_key(env_file: str | None) -> str:
    if os.environ.get("TOAPIS_API_KEY"):
        return os.environ["TOAPIS_API_KEY"].strip()
    candidates = [env_file] if env_file else [
        os.path.expanduser("~/Downloads/ctg_keys.env"),
        ".env",
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            with open(path) as f:
                for line in f:
                    s = line.strip()
                    if s.startswith("TOAPIS_API_KEY="):
                        return s.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("TOAPIS_API_KEY not found in environment or --env-file")


def upload_image(key: str, path: str) -> str:
    cmd = [
        "curl", "-sS", "--fail-with-body",
        "-X", "POST", f"{BASE}/uploads/images",
        "-H", f"Authorization: Bearer {key}",
        "-F", f"file=@{path}",
        "-F", "purpose=generation",
    ]
    out = subprocess.check_output(cmd).decode()
    data = json.loads(out)
    url = data.get("data", {}).get("url") or data.get("url")
    if not url:
        raise RuntimeError(f"Upload failed: {out[:300]}")
    return url


def api_json(key: str, method: str, path: str, payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
    }
    req = urllib.request.Request(f"{BASE}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError(f"HTTP {e.code} {path}: {body[:500]}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate/edit an image via ToAPIs NB3 Official")
    ap.add_argument("--out", required=True, help="Output image file path")
    ap.add_argument("--prompt-file", required=True, help="Text file containing the prompt")
    ap.add_argument("--refs", nargs="*", default=[], help="Reference image file paths")
    ap.add_argument("--model", default="gemini-nano-banana-3-official", help="ToAPIs model ID")
    ap.add_argument("--size", default="16:9", help="Aspect ratio or size (default: 16:9)")
    ap.add_argument("--env-file", default=None, help="Optional .env file containing TOAPIS_API_KEY")
    ap.add_argument("--max-polls", type=int, default=90, help="Max poll iterations (3s each)")
    args = ap.parse_args()

    with open(args.prompt_file) as f:
        prompt = f.read().strip()

    key = load_key(args.env_file)
    urls = []
    for ref in args.refs:
        url = upload_image(key, ref)
        print(f"Uploaded: {os.path.basename(ref)} -> {url[:60]}...", flush=True)
        urls.append(url)

    payload = {
        "model": args.model,
        "prompt": prompt,
        "size": args.size,
        "n": 1,
    }
    if urls:
        payload["image_urls"] = urls

    res = api_json(key, "POST", "/images/generations", payload)
    task_id = res.get("id") or res.get("task_id") or res.get("data", {}).get("id")
    img_url = None
    if not task_id:
        for d in (res.get("data") or []):
            if isinstance(d, dict) and d.get("url"):
                img_url = d["url"]
                break
        if not img_url:
            raise RuntimeError(f"No task_id or immediate URL: {json.dumps(res)[:400]}")
    else:
        print(f"Submitted task: {task_id}", flush=True)
        for i in range(args.max_polls):
            time.sleep(3)
            st = api_json(key, "GET", f"/images/generations/{task_id}")
            status = (st.get("status") or st.get("data", {}).get("status") or "").lower()
            prog = st.get("progress", "")
            print(f"  poll {i + 1}: status={status} progress={prog}", flush=True)
            if status in ("completed", "succeeded", "success"):
                cand = (
                    st.get("result", {}).get("data")
                    or st.get("data", {}).get("result", {}).get("data")
                    or st.get("data")
                    or []
                )
                if isinstance(cand, list) and cand and isinstance(cand[0], dict):
                    img_url = cand[0].get("url")
                elif isinstance(cand, dict):
                    img_url = cand.get("url") or (cand.get("images") or [None])[0]
                if not img_url:
                    raise RuntimeError(f"Completed without URL: {json.dumps(st)[:500]}")
                break
            if status in ("failed", "error", "cancelled"):
                raise RuntimeError(f"Task failed: {json.dumps(st)[:500]}")
        if not img_url:
            raise RuntimeError(f"Timed out polling ToAPIs task {task_id}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    subprocess.run(["curl", "-sS", "--fail", "-L", img_url, "-o", args.out], check=True)
    print(f"SAVED: {args.out}", flush=True)


if __name__ == "__main__":
    main()
