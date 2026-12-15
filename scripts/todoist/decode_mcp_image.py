#!/usr/bin/env python3
"""
decode_mcp_image.py — Materialize a Todoist MCP attachment image to a real file

WHY THIS EXISTS
---------------
Todoist MCP `view-attachment` returns the file as an embedded data URL, e.g.:

    data:image/png;base64,iVBORw0KGgoAAAANSUhEUg...

For larger images (hundreds of KB), the agent chat UI often truncates that
payload and fails the inline image preview ("image bytes are truncated").
The *full* base64 blob is still written to the session MCP call log file
referenced in the tool response (look for "Full output written to: …").

This script turns that blob into a normal PNG/JPEG/etc under /tmp so you can
open it with the image reader (`read_file` on the printed path).

WHEN TO USE (agent workflow)
----------------------------
1. `find-comments` on the task → get `fileAttachment.fileUrl`
2. `view-attachment` with that `fileUrl`
3. If the image is truncated / not viewable inline, note the MCP log path from
   the tool response (e.g. …/mcp/call-….txt)
4. Run this script on that path
5. Open the printed output path with the image reader and describe the image

Do NOT use browser/curl/WebFetch for `files.todoist.com` as the first option;
prefer this MCP + decode path.

USAGE
-----
  # From repo root — decode a session MCP log file
  ./scripts/todoist/decode_mcp_image.py /path/to/mcp/call-….txt

  # Quiet mode: print only the output path (easy to chain)
  ./scripts/todoist/decode_mcp_image.py -q /path/to/mcp/call-….txt

  # Explicit output path
  ./scripts/todoist/decode_mcp_image.py -o /tmp/order.png /path/to/blob.txt

  # Stdin
  ./scripts/todoist/decode_mcp_image.py < /path/to/blob.txt
  pbpaste | ./scripts/todoist/decode_mcp_image.py

INPUT FORMATS ACCEPTED
----------------------
  • Full data URL:  data:image/png;base64,<payload>
  • Raw base64 of an image (assumes PNG if magic bytes don't say otherwise)
  • An MCP log file whose contents are (or contain) one of the above

OUTPUT
------
  Default: /tmp/mcp_image_<random>.png  (extension from magic bytes / mime)
  With -o: the path you pass
  With -q: stdout is only that path; diagnostics go to stderr otherwise via exit code

EXIT CODES
----------
  0  success
  1  empty input, bad base64, or not an image data blob
"""

from __future__ import annotations

import argparse
import base64
import os
import re
import sys
import tempfile
from pathlib import Path

DATA_URL_RE = re.compile(
    r"data:(?P<mime>image/[a-zA-Z0-9.+-]+);base64,(?P<data>[A-Za-z0-9+/=\s]+)",
    re.IGNORECASE,
)

MIME_TO_EXT = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/gif": ".gif",
    "image/webp": ".webp",
    "image/svg+xml": ".svg",
    "image/bmp": ".bmp",
    "image/tiff": ".tiff",
}


def extract_payload(text: str) -> tuple[str, str]:
    """Return (mime_type, base64_payload) from data URL or raw base64 text."""
    match = DATA_URL_RE.search(text)
    if match:
        mime = match.group("mime").lower()
        data = match.group("data")
        return mime, re.sub(r"\s+", "", data)

    stripped = text.strip()
    # Strip optional data-URL prefix if regex missed (e.g. truncated mime).
    if stripped.lower().startswith("data:") and "," in stripped:
        header, data = stripped.split(",", 1)
        mime = "image/png"
        if ";base64" in header.lower() and header.lower().startswith("data:"):
            mime = header[5:].split(";", 1)[0].strip().lower() or mime
        return mime, re.sub(r"\s+", "", data)

    # Raw base64 blob (no data URL wrapper).
    compact = re.sub(r"\s+", "", stripped)
    if not re.fullmatch(r"[A-Za-z0-9+/=]+", compact):
        raise ValueError(
            "Input does not look like a data:image/...;base64,... URL or raw base64"
        )
    return "image/png", compact


def decode_base64(payload: str) -> bytes:
    pad = (-len(payload)) % 4
    if pad:
        payload += "=" * pad
    try:
        return base64.b64decode(payload, validate=False)
    except Exception as exc:  # noqa: BLE001 — surface a clean CLI error
        raise ValueError(f"base64 decode failed: {exc}") from exc


def sniff_extension(raw: bytes, mime: str) -> str:
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if raw.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if raw.startswith(b"GIF87a") or raw.startswith(b"GIF89a"):
        return ".gif"
    if raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
        return ".webp"
    return MIME_TO_EXT.get(mime, ".bin")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Decode a Todoist/MCP view-attachment data-URL (or base64 blob) "
            "into a real image file under /tmp."
        ),
        epilog=(
            "Typical agent flow: view-attachment → if truncated, run this on the "
            "MCP log path printed in the tool response → read_file the output path."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Path to MCP log / blob file. Omit or use '-' to read stdin.",
    )
    parser.add_argument(
        "-o",
        "--out",
        help="Output path. Default: a temp file under /tmp with the right extension.",
    )
    parser.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="Print only the output path (for scripting).",
    )
    args = parser.parse_args(argv)

    if args.input in (None, "-"):
        text = sys.stdin.read()
        source = "stdin"
    else:
        path = Path(args.input)
        text = path.read_text(encoding="utf-8", errors="replace")
        source = str(path)

    if not text.strip():
        print("error: empty input", file=sys.stderr)
        return 1

    try:
        mime, payload = extract_payload(text)
        raw = decode_base64(payload)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not raw:
        print("error: decoded zero bytes", file=sys.stderr)
        return 1

    ext = sniff_extension(raw, mime)

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
    else:
        fd, name = tempfile.mkstemp(prefix="mcp_image_", suffix=ext, dir="/tmp")
        os.close(fd)
        out = Path(name)

    out.write_bytes(raw)

    if args.quiet:
        print(out)
    else:
        print(f"source:  {source}")
        print(f"mime:    {mime}")
        print(f"bytes:   {len(raw)}")
        print(f"output:  {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
