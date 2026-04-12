#!/usr/bin/env python3
"""Undetectable.ai API CLI wrapper — stdlib only, no pip dependencies."""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# ── Config ───────────────────────────────────────────────────────────────────

API_KEY = os.environ.get("UNDETECTABLE_API_KEY", "")
USER_ID = os.environ.get("UNDETECTABLE_USER_ID", "")

DETECT_BASE = "https://ai-detect.undetectable.ai"
HUMANIZE_BASE = "https://humanize.undetectable.ai"
STYLE_BASE = "https://style.undetectable.ai"
IMAGE_BASE = "https://ai-image-detect.undetectable.ai"

SERVICE_URLS = {
    "detect": DETECT_BASE,
    "humanize": HUMANIZE_BASE,
    "style": STYLE_BASE,
    "image": IMAGE_BASE,
}


# ── HTTP helpers ─────────────────────────────────────────────────────────────

def _request(method: str, url: str, headers: dict | None = None,
             body: dict | None = None, raw_body: bytes | None = None,
             timeout: int = 30) -> dict | str:
    """Generic HTTP request returning parsed JSON or raw text."""
    hdrs = headers or {}
    hdrs.setdefault("User-Agent", "UndetectableCLI/1.0")
    hdrs.setdefault("Accept", "application/json")
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        hdrs.setdefault("Content-Type", "application/json")
    elif raw_body is not None:
        data = raw_body

    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode()
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return raw
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode() if exc.fp else ""
        print(f"HTTP {exc.code}: {exc.reason}", file=sys.stderr)
        if error_body:
            print(error_body, file=sys.stderr)
        sys.exit(1)


def _auth_header(service: str = "default") -> dict:
    """Return auth header dict. Style API uses x-api-key for non-credits endpoints."""
    if not API_KEY:
        print("Error: UNDETECTABLE_API_KEY env var not set.", file=sys.stderr)
        sys.exit(1)
    if service == "style":
        return {"x-api-key": API_KEY}
    return {"apikey": API_KEY}


def _poll(url: str, req_id: str, body_extra: dict | None = None,
          interval: int = 3, max_wait: int = 300) -> dict:
    """Poll a query endpoint until status != 'pending'."""
    elapsed = 0
    while elapsed < max_wait:
        payload = {"id": req_id}
        if body_extra:
            payload.update(body_extra)

        # Some endpoints use POST /query, others GET /requests/{id}
        if "/requests/" in url:
            result = _request("GET", url, headers=_auth_header())
        else:
            result = _request("POST", url, headers={
                **_auth_header(), "Content-Type": "application/json"
            }, body=payload)

        status = result.get("status", "") if isinstance(result, dict) else ""
        if status == "done":
            return result
        if status == "error":
            print(f"Error from API: {json.dumps(result, indent=2)}", file=sys.stderr)
            sys.exit(1)

        time.sleep(interval)
        elapsed += interval

    print(f"Timeout after {max_wait}s waiting for {req_id}", file=sys.stderr)
    sys.exit(1)


def _read_text_input(text_or_path: str) -> str:
    """If argument is a file path, read it; otherwise return as-is."""
    p = Path(text_or_path)
    if p.is_file():
        return p.read_text(encoding="utf-8")
    return text_or_path


def _pp(data):
    """Pretty-print JSON to stdout."""
    print(json.dumps(data, indent=2, ensure_ascii=False))


# ── Credits ──────────────────────────────────────────────────────────────────

def cmd_credits(args):
    """Check credits for a service."""
    base = SERVICE_URLS.get(args.service, DETECT_BASE)
    result = _request("GET", f"{base}/check-user-credits", headers=_auth_header())
    _pp(result)


# ── Text Detection ───────────────────────────────────────────────────────────

def cmd_detect(args):
    """Submit text for AI detection, poll, and return scores."""
    text = _read_text_input(args.text)
    if len(text.split()) < 25:
        print("Warning: minimum ~200 chars / 25 words recommended for accurate detection.",
              file=sys.stderr)

    payload = {
        "text": text,
        "key": API_KEY,
        "model": "xlm_ud_detector",
    }
    result = _request("POST", f"{DETECT_BASE}/detect",
                       headers={"Content-Type": "application/json"},
                       body=payload)
    req_id = result.get("id")
    if not req_id:
        print("No ID returned from detect endpoint.", file=sys.stderr)
        _pp(result)
        sys.exit(1)

    print(f"Submitted. ID: {req_id}  Polling...", file=sys.stderr)
    final = _poll(f"{DETECT_BASE}/query", req_id)

    # Format output
    details = final.get("result_details", {})
    output = {
        "id": final.get("id"),
        "overall_score": final.get("result"),
        "interpretation": _interpret_score(final.get("result", 0)),
        "details": details,
    }
    _pp(output)


def _interpret_score(score: float) -> str:
    if score < 50:
        return "Likely HUMAN"
    if score <= 60:
        return "Possibly AI-generated"
    return "Likely AI-generated"


def cmd_detect_status(args):
    """Check status of an existing detection request."""
    result = _request("POST", f"{DETECT_BASE}/query",
                       headers={"Content-Type": "application/json"},
                       body={"id": args.id})
    _pp(result)


# ── Humanization ─────────────────────────────────────────────────────────────

READABILITY_CHOICES = ["High School", "University", "Doctorate", "Journalist", "Marketing"]
PURPOSE_CHOICES = [
    "General Writing", "Essay", "Article", "Marketing Material",
    "Story", "Cover Letter", "Report", "Business Material", "Legal Material",
]
STRENGTH_CHOICES = ["Quality", "Balanced", "More Human"]
MODEL_CHOICES = ["v2", "v11", "v11sr"]


def cmd_humanize(args):
    """Submit text for humanization, poll, and return result."""
    text = _read_text_input(args.text)
    if len(text) < 50:
        print("Error: minimum 50 characters required.", file=sys.stderr)
        sys.exit(1)

    payload = {
        "content": text,
        "readability": args.readability,
        "purpose": args.purpose,
    }
    if args.strength:
        payload["strength"] = args.strength
    if args.model:
        payload["model"] = args.model

    result = _request("POST", f"{HUMANIZE_BASE}/submit",
                       headers={**_auth_header(), "Content-Type": "application/json"},
                       body=payload)
    doc_id = result.get("id")
    if not doc_id:
        print("No ID returned from submit endpoint.", file=sys.stderr)
        _pp(result)
        sys.exit(1)

    print(f"Submitted. ID: {doc_id}  Polling...", file=sys.stderr)
    final = _poll_humanize(doc_id)
    _pp(final)


def _poll_humanize(doc_id: str, interval: int = 5, max_wait: int = 300) -> dict:
    """Poll humanize /document endpoint until output is available."""
    elapsed = 0
    while elapsed < max_wait:
        result = _request("POST", f"{HUMANIZE_BASE}/document",
                           headers={**_auth_header(), "Content-Type": "application/json"},
                           body={"id": doc_id})
        output = result.get("output")
        if output:
            return {
                "id": result.get("id"),
                "output": output,
                "readability": result.get("readability"),
                "purpose": result.get("purpose"),
            }
        time.sleep(interval)
        elapsed += interval

    print(f"Timeout after {max_wait}s waiting for humanization {doc_id}", file=sys.stderr)
    sys.exit(1)


def cmd_humanize_status(args):
    """Check status of an existing humanization document."""
    result = _request("POST", f"{HUMANIZE_BASE}/document",
                       headers={**_auth_header(), "Content-Type": "application/json"},
                       body={"id": args.id})
    _pp(result)


def cmd_humanize_list(args):
    """List past humanization documents."""
    payload = {}
    if args.offset:
        payload["offset"] = args.offset
    result = _request("POST", f"{HUMANIZE_BASE}/list",
                       headers={**_auth_header(), "Content-Type": "application/json"},
                       body=payload)
    _pp(result)


def cmd_rehumanize(args):
    """Rehumanize an existing document."""
    result = _request("POST", f"{HUMANIZE_BASE}/rehumanize",
                       headers={**_auth_header(), "Content-Type": "application/json"},
                       body={"id": args.id})
    new_id = result.get("id")
    if not new_id:
        _pp(result)
        sys.exit(1)

    print(f"Rehumanizing. New ID: {new_id}  Polling...", file=sys.stderr)
    final = _poll_humanize(new_id)
    _pp(final)


# ── Image Detection ──────────────────────────────────────────────────────────

CONTENT_TYPES = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".webp": "image/webp", ".gif": "image/gif", ".bmp": "image/bmp",
    ".tiff": "image/tiff", ".heic": "image/heic", ".heif": "image/heif",
    ".avif": "image/avif", ".pdf": "application/pdf",
}


def cmd_image_detect(args):
    """Upload image, submit for AI detection, poll, return result."""
    filepath = Path(args.file)
    if not filepath.is_file():
        print(f"File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    # Sanitize filename (no spaces)
    clean_name = filepath.name.replace(" ", "_")
    ext = filepath.suffix.lower()
    content_type = CONTENT_TYPES.get(ext, "application/octet-stream")

    # Step 1: Get presigned URL
    presigned = _request(
        "GET",
        f"{IMAGE_BASE}/get-presigned-url?file_name={urllib.parse.quote(clean_name)}",
        headers=_auth_header(),
    )
    presigned_url = presigned.get("presigned_url")
    file_path_remote = presigned.get("file_path")
    if not presigned_url:
        print("Failed to get presigned URL.", file=sys.stderr)
        _pp(presigned)
        sys.exit(1)

    # Step 2: Upload image
    image_data = filepath.read_bytes()
    upload_req = urllib.request.Request(
        presigned_url, data=image_data, method="PUT",
        headers={"Content-Type": content_type, "x-amz-acl": "private"},
    )
    urllib.request.urlopen(upload_req, timeout=60)
    print(f"Uploaded {clean_name}.", file=sys.stderr)

    # Step 3: Submit for detection
    detect_url = f"https://ai-image-detector-prod.nyc3.digitaloceanspaces.com/{file_path_remote}"
    detect_payload = {
        "key": API_KEY,
        "url": detect_url,
        "generate_preview": False,
        "generate_analysis_details": True,
        "generate_heatmap_overlayed": True,
    }
    result = _request("POST", f"{IMAGE_BASE}/detect",
                       headers={"Content-Type": "application/json"},
                       body=detect_payload)
    img_id = result.get("id")
    if not img_id:
        print("No ID returned from image detect.", file=sys.stderr)
        _pp(result)
        sys.exit(1)

    print(f"Detection submitted. ID: {img_id}  Polling...", file=sys.stderr)

    # Step 4: Poll for results
    final = _poll(f"{IMAGE_BASE}/query", img_id)
    _pp(final)


def cmd_image_detect_status(args):
    """Check status of an existing image detection request."""
    result = _request("POST", f"{IMAGE_BASE}/query",
                       headers={"Content-Type": "application/json"},
                       body={"id": args.id})
    _pp(result)


def cmd_image_bulk(args):
    """Upload a ZIP of images for bulk detection."""
    filepath = Path(args.file)
    if not filepath.is_file():
        print(f"File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    clean_name = filepath.name.replace(" ", "_")

    # Get presigned URL
    presigned = _request(
        "GET",
        f"{IMAGE_BASE}/get-presigned-url?file_name={urllib.parse.quote(clean_name)}",
        headers=_auth_header(),
    )
    presigned_url = presigned.get("presigned_url")
    file_path_remote = presigned.get("file_path")

    # Upload ZIP
    zip_data = filepath.read_bytes()
    upload_req = urllib.request.Request(
        presigned_url, data=zip_data, method="PUT",
        headers={"Content-Type": "application/zip", "x-amz-acl": "private"},
    )
    urllib.request.urlopen(upload_req, timeout=120)
    print(f"Uploaded {clean_name}.", file=sys.stderr)

    # Submit bulk detection
    bulk_url = f"https://ai-image-detector-prod.nyc3.digitaloceanspaces.com/{file_path_remote}"
    payload = {
        "key": API_KEY,
        "url": bulk_url,
        "generate_preview": False,
        "generate_analysis_details": True,
        "model": "generic",
    }
    result = _request("POST", f"{IMAGE_BASE}/bulk-upload",
                       headers={"Content-Type": "application/json"},
                       body=payload)
    _pp(result)


# ── Writing Style ────────────────────────────────────────────────────────────

def cmd_style_presets(args):
    """List preset writing styles."""
    result = _request("GET", f"{STYLE_BASE}/writing-style-presets",
                       headers=_auth_header("style"))
    _pp(result)


def cmd_style_list(args):
    """List all custom writing styles."""
    result = _request("GET", f"{STYLE_BASE}/writing-styles",
                       headers=_auth_header("style"))
    _pp(result)


def cmd_style_create(args):
    """Create a new custom writing style from sample text."""
    sample = _read_text_input(args.sample)
    payload = {"name": args.name, "input": sample}
    result = _request("POST", f"{STYLE_BASE}/writing-styles",
                       headers={**_auth_header("style"), "Content-Type": "application/json"},
                       body=payload)
    _pp(result)
    style_id = result.get("id")
    if style_id:
        print(f"\nStyle created (ID: {style_id}). Status will be 'pending' until processed.",
              file=sys.stderr)


def cmd_style_delete(args):
    """Delete a writing style."""
    result = _request("DELETE", f"{STYLE_BASE}/writing-styles/{args.id}",
                       headers=_auth_header("style"))
    _pp(result)


def cmd_style_generate(args):
    """Generate content using a writing style, poll, return result."""
    text = _read_text_input(args.input)
    if len(text) < 10:
        print("Error: input must be at least 10 characters.", file=sys.stderr)
        sys.exit(1)

    payload = {
        "writingStyleId": args.style_id,
        "input": text,
        "humanized": args.humanize,
    }
    result = _request("POST", f"{STYLE_BASE}/requests",
                       headers={**_auth_header("style"), "Content-Type": "application/json"},
                       body=payload)
    req_id = result.get("id")
    if not req_id:
        print("No ID returned from style generate.", file=sys.stderr)
        _pp(result)
        sys.exit(1)

    print(f"Submitted. ID: {req_id}  Polling...", file=sys.stderr)
    final = _poll_style(req_id)
    _pp(final)


def _poll_style(req_id: str, interval: int = 3, max_wait: int = 300) -> dict:
    """Poll style /requests/{id} endpoint until done."""
    elapsed = 0
    while elapsed < max_wait:
        result = _request("GET", f"{STYLE_BASE}/requests/{req_id}",
                           headers=_auth_header("style"))
        status = result.get("status", "")
        if status == "done":
            return {
                "id": result.get("id"),
                "output": result.get("output"),
                "assistant_output": result.get("assistantOutput"),
                "humanized_output": result.get("humanizedOutput"),
            }
        if status == "error":
            print(f"Error: {json.dumps(result, indent=2)}", file=sys.stderr)
            sys.exit(1)
        time.sleep(interval)
        elapsed += interval

    print(f"Timeout after {max_wait}s", file=sys.stderr)
    sys.exit(1)


# ── CLI Argument Parsing ─────────────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="undetectable",
        description="Undetectable.ai API CLI — detect, humanize, image-detect, style",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # credits
    p = sub.add_parser("credits", help="Check credits for a service")
    p.add_argument("--service", choices=list(SERVICE_URLS.keys()), default="detect",
                   help="Service to check (default: detect)")
    p.set_defaults(func=cmd_credits)

    # detect
    p = sub.add_parser("detect", help="Detect AI-generated text")
    p.add_argument("text", help="Text string or path to a text file")
    p.set_defaults(func=cmd_detect)

    # detect-status
    p = sub.add_parser("detect-status", help="Check detection request status")
    p.add_argument("id", help="Request ID")
    p.set_defaults(func=cmd_detect_status)

    # humanize
    p = sub.add_parser("humanize", help="Humanize AI-generated text")
    p.add_argument("text", help="Text string or path to a text file")
    p.add_argument("--readability", choices=READABILITY_CHOICES, default="University",
                   help="Readability level (default: University)")
    p.add_argument("--purpose", choices=PURPOSE_CHOICES, default="General Writing",
                   help="Content purpose (default: General Writing)")
    p.add_argument("--strength", choices=STRENGTH_CHOICES, default=None,
                   help="Humanization strength (default: Balanced)")
    p.add_argument("--model", choices=MODEL_CHOICES, default=None,
                   help="Model: v2=multilingual, v11=English high, v11sr=English best")
    p.set_defaults(func=cmd_humanize)

    # humanize-status
    p = sub.add_parser("humanize-status", help="Check humanization document status")
    p.add_argument("id", help="Document ID")
    p.set_defaults(func=cmd_humanize_status)

    # humanize-list
    p = sub.add_parser("humanize-list", help="List past humanization documents")
    p.add_argument("--offset", type=int, default=None, help="Pagination offset")
    p.set_defaults(func=cmd_humanize_list)

    # rehumanize
    p = sub.add_parser("rehumanize", help="Rehumanize an existing document")
    p.add_argument("id", help="Document ID")
    p.set_defaults(func=cmd_rehumanize)

    # image-detect
    p = sub.add_parser("image-detect", help="Detect AI-generated image")
    p.add_argument("file", help="Path to image file")
    p.set_defaults(func=cmd_image_detect)

    # image-detect-status
    p = sub.add_parser("image-detect-status", help="Check image detection status")
    p.add_argument("id", help="Detection ID")
    p.set_defaults(func=cmd_image_detect_status)

    # image-bulk
    p = sub.add_parser("image-bulk", help="Bulk detect images from ZIP")
    p.add_argument("file", help="Path to ZIP file")
    p.set_defaults(func=cmd_image_bulk)

    # style-presets
    p = sub.add_parser("style-presets", help="List preset writing styles")
    p.set_defaults(func=cmd_style_presets)

    # style-list
    p = sub.add_parser("style-list", help="List custom writing styles")
    p.set_defaults(func=cmd_style_list)

    # style-create
    p = sub.add_parser("style-create", help="Create custom writing style")
    p.add_argument("name", help="Style name")
    p.add_argument("sample", help="Sample text string or path to text file")
    p.set_defaults(func=cmd_style_create)

    # style-delete
    p = sub.add_parser("style-delete", help="Delete a writing style")
    p.add_argument("id", help="Style ID")
    p.set_defaults(func=cmd_style_delete)

    # style-generate
    p = sub.add_parser("style-generate", help="Generate content with a writing style")
    p.add_argument("style_id", help="Writing style ID")
    p.add_argument("input", help="Input text or path to text file")
    p.add_argument("--humanize", action="store_true", default=False,
                   help="Also humanize the output")
    p.set_defaults(func=cmd_style_generate)

    return parser


def main():
    if not API_KEY:
        print("Error: Set UNDETECTABLE_API_KEY environment variable.", file=sys.stderr)
        print("  export UNDETECTABLE_API_KEY='your-api-key'", file=sys.stderr)
        sys.exit(1)

    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
