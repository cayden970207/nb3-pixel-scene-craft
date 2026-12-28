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


def sanitize_error_text(text: str, key: str) -> str:
    if key:
        return text.replace(key, "[REDACTED]")
    return text


def extract_task_id(res: object) -> str | None:
    if not isinstance(res, dict):
        return None
    data = res.get("data")
    data_dict = data if isinstance(data, dict) else {}
    task_id = res.get("id") or res.get("task_id") or data_dict.get("id") or data_dict.get("task_id")
    return str(task_id) if task_id else None


def extract_poll_status(st: object) -> str:
    if not isinstance(st, dict):
        return ""
    data = st.get("data")
    data_dict = data if isinstance(data, dict) else {}
    raw = st.get("status") or data_dict.get("status") or ""
    return str(raw).lower()


def extract_image_url(payload: object) -> str | None:
    if not isinstance(payload, dict):
        return None

    candidates: list[object] = []
    result = payload.get("result")
    if isinstance(result, dict):
        candidates.append(result.get("data"))
        candidates.append(result)

    data = payload.get("data")
    if isinstance(data, dict):
        nested_result = data.get("result")
        if isinstance(nested_result, dict):
            candidates.append(nested_result.get("data"))
            candidates.append(nested_result)
        candidates.append(data)
    elif isinstance(data, list):
        candidates.append(data)

    candidates.append(payload)

    for cand in candidates:
        if isinstance(cand, list):
            for item in cand:
                if isinstance(item, dict) and item.get("url"):
                    return str(item["url"])
        elif isinstance(cand, dict):
            if cand.get("url"):
                return str(cand["url"])
            images = cand.get("images")
            if isinstance(images, list) and images:
                first = images[0]
                if isinstance(first, str) and first:
                    return first
                if isinstance(first, dict) and first.get("url"):
                    return str(first["url"])
    return None


def upload_image(key: str, path: str) -> str:
    cmd = [
        "curl", "-sS", "--fail-with-body",
        "--config", "-",
        "-X", "POST", f"{BASE}/uploads/images",
        "-F", f"file=@{path}",
        "-F", "purpose=generation",
    ]
    curl_cfg = f'header = "Authorization: Bearer {key}"\n'
    try:
        proc = subprocess.run(
            cmd,
            input=curl_cfg,
            text=True,
            capture_output=True,
            check=True,
        )
    except subprocess.CalledProcessError as exc:
        detail = sanitize_error_text((exc.stderr or exc.stdout or "").strip(), key)
        raise RuntimeError(f"Upload failed (exit {exc.returncode}): {detail[:300]}") from None

    out = proc.stdout
    try:
        data = json.loads(out)
    except json.JSONDecodeError:
        raise RuntimeError(f"Upload returned invalid JSON: {sanitize_error_text(out, key)[:300]}") from None

    url = extract_image_url(data)
    if not url:
        raise RuntimeError(f"Upload failed: {sanitize_error_text(out, key)[:300]}")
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
        body = sanitize_error_text(e.read().decode(errors="replace"), key)
        raise RuntimeError(f"HTTP {e.code} {path}: {body[:500]}") from None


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
    task_id = extract_task_id(res)
    img_url = None
    if not task_id:
        img_url = extract_image_url(res)
        if not img_url:
            raise RuntimeError(f"No task_id or immediate URL: {json.dumps(res)[:400]}")
    else:
        print(f"Submitted task: {task_id}", flush=True)
        for i in range(args.max_polls):
            time.sleep(3)
            st = api_json(key, "GET", f"/images/generations/{task_id}")
            status = extract_poll_status(st)
            prog = st.get("progress", "") if isinstance(st, dict) else ""
            print(f"  poll {i + 1}: status={status} progress={prog}", flush=True)
            if status in ("completed", "succeeded", "success"):
                img_url = extract_image_url(st)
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
