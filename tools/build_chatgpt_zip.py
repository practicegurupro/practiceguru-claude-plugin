#!/usr/bin/env python3
"""Build dist/practiceguru-chatgpt.zip: the same plugin in the Agent Plugins format ChatGPT installs.

Source of truth stays practiceguru/ (Claude plugin). Run: python3 tools/build_chatgpt_zip.py
"""
import json, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "practiceguru"
OUT = ROOT / "dist" / "practiceguru-chatgpt.zip"

claude = json.loads((SRC / ".claude-plugin" / "plugin.json").read_text())
mcp = json.loads((SRC / ".mcp.json").read_text())

manifest = {
    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "name": claude["name"],
    "version": claude["version"],
    "description": claude["description"],
    "author": claude["author"],
    "homepage": claude["homepage"],
    "repository": claude["repository"],
    "license": claude["license"],
    "keywords": claude["keywords"],
    "extensions": {"com.openai": {"interface": {
        "capabilities": ["skills"],
        "category": "Productivity",
        "composerIcon": "./assets/icon.png",
        "logo": "./assets/icon.png",
        "developerName": "PracticeGuru",
        "displayName": claude["displayName"],
        "shortDescription": "Due dates, client reminders and tax posters for Indian CAs",
        "longDescription": claude["description"],
        "defaultPrompt": [
            "What is due this week?",
            "Write a GST due date reminder for my clients",
            "Make a due date poster with my firm name",
        ],
    }}},
}
# Agent Plugins mcp.json: Claude's "http" is the streamable-http transport
servers = {k: {"type": "streamable-http", "url": v["url"]} for k, v in mcp["mcpServers"].items()}
mcp_doc = {"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcpServers": servers}

skills = sorted((SRC / "skills").rglob("*"))
assert any(p.name == "SKILL.md" for p in skills), "no skills found"
assert all(s["url"].startswith("https://") for s in servers.values())

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("plugin.json", json.dumps(manifest, indent=2) + "\n")
    z.writestr("mcp.json", json.dumps(mcp_doc, indent=2) + "\n")
    z.write(SRC / ".claude-plugin" / "icon.png", "assets/icon.png")
    for p in skills:
        if p.is_file():
            z.write(p, p.relative_to(SRC).as_posix())
print(OUT, OUT.stat().st_size, "bytes")
