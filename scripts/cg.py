#!/usr/bin/env python3
"""Quickly generate a file from a natural‑language description."""
import sys
sys.path.insert(0, '/home/stowolfy/.hermes/utils')
from codex_wrapper import run_codex_for_agent

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: cg.py <agent_id> '<desc>' [output]")
        sys.exit(1)
    agent = sys.argv[1]
    desc = sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else None
    for chunk in run_codex_for_agent(agent, desc, mode="exec"):
        print(chunk, end="", flush=True)
    if out:
        pass