#!/usr/bin/env python3
"""Entry point for the Swarm to invoke Codex via the wrapper.
Usage: codex_agent.py <agent_id> '<task>' [mode]
"""
import sys
sys.path.insert(0, '/home/stockwolfy/.hermes/utils')
from codex_wrapper import run_codex_for_agent

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: codex_agent.py <agent_id> '<task>' [mode]")
        sys.exit(1)
    agent_id = sys.argv[1]
    task = sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "exec"
    for chunk in run_codex_for_agent(agent_id, task, mode=mode):
        print(chunk, end="", flush=True)