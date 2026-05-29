#!/usr/bin/env python3
"""Launch Codex in MCP-server mode so other agents can call it via stdio."""
import subprocess
import os

env = os.environ.copy()
env["OPENAI_BASE_URL"] = "http://127.0.0.1:8123/v1"
env["OPENAI_API_KEY"]   = "none"
# optional: force model
env["CODEX_MODEL"]      = "0f974885d5045d79ad56d539c5f8ee6cba2a1513"

proc = subprocess.Popen(
    ["codex", "mcp-server"],
    env=env,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
)
for line in proc.stdout:
    print(line, end="")
proc.wait()