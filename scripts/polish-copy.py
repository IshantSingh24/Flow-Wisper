#!/usr/bin/env python3
"""Refines English release notes in site/changelog.json with Gemini Argon (ZenMux)."""
import json
import os
import re
import sys
import urllib.request

MODEL = "google/gemini-4-argon"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def chat(system, prompt):
    body = json.dumps({"model": MODEL, "temperature": 0.4, "max_tokens": 8000, "messages": [
        {"role": "system", "content": system}, {"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request("https://zenmux.ai/api/v1/chat/completions", body, {
        "Authorization": "Bearer " + os.environ["ZENMUX_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        out = json.load(r)["choices"][0]["message"]["content"].strip()
    m = re.match(r"^```[a-zA-Z]*\n(.*)\n```$", out, re.S)
    return m.group(1) if m else out


def changelog(version=None):
    path = os.path.join(ROOT, "site/changelog.json")
    data = json.load(open(path, encoding="utf-8"))
    entry = next((v for v in data if (v["version"] == version if version else not v.get("date"))), None)
    if not entry:
        sys.exit("polish-copy: no such changelog entry")
    src = {"title": entry["title"], "summary": entry["summary"],
           "items": [{"title": i["title"], "text": i["text"]} for i in entry["items"]]}
    system = """You are the English copy editor for Flow Wisper (live captions, simultaneous interpreting, and AI meeting notes).
Keep sentences crisp, direct, and clear. Never alter facts, counts, or product names (Flow Wisper, Ling, Ming, BlackHole, OpenRouter, ZenMux, Google Translate).
Return JSON with the exact same structure."""
    edited = json.loads(chat(system, json.dumps(src, indent=2)))
    entry["title"], entry["summary"] = edited["title"], edited["summary"]
    for dst, upd in zip(entry["items"], edited["items"]):
        dst["title"], dst["text"] = upd["title"], upd["text"]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    changelog(sys.argv[2] if len(sys.argv) > 2 else None)
