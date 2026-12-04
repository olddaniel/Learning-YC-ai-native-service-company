#!/usr/bin/env python3
"""Fetch the official transcript of the talk from the YC Startup Library page.

Writes source/transcript.txt (git-ignored). The YC page embeds the article,
its chapters and the transcript as JSON in the root element's data-page attribute.
Uses curl so the session's network proxy and certificates are picked up.
"""
import html
import json
import os
import re
import subprocess
import sys

URL = "https://www.ycombinator.com/library/Rk-how-to-build-an-ai-native-services-company"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "source", "transcript.txt"))


def main():
    page = subprocess.run(
        ["curl", "-sSL", "--max-time", "30", URL], check=True, capture_output=True, text=True
    ).stdout
    m = re.search(r'data-page="([^"]*)"', page)
    if not m:
        sys.exit("Couldn't find the page data; the YC page layout may have changed.")
    art = json.loads(html.unescape(m.group(1)))["props"]["article"]
    lines = [art["title"], f"{art['author']} | {art['created_at'][:10]} | {art['link']}", "", "Chapters:"]
    lines += [f"  {s // 60}:{s % 60:02d} {t.lstrip('— ')}" for s, t in art["video_chapters"]]
    lines += ["", "Transcript:", art["transcript"]]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
