#!/usr/bin/env python3
"""Apply a model-generated edit to a file (sandbox-controlled)."""
import sys
from hermes_tools.utils.codex_wrapper import run_codex_for_agent

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: codex_edit.py <agent_id> '<instruction>' <file> [sandbox]")
        sys.exit(1)
    agent = sys.argv[1]
    instr = sys.argv[2]
    path  = sys.argv[3]
    sandbox = sys.argv[4] if len(sys.argv) > 4 else "workspace-write"

    for chunk in run_codex_for_agent(agent,
                                     f"Edit {path}: {instr}",
                                     mode="edit",
                                     extra_args=["-s", sandbox, "-c", path]):
        print(chunk, end="", flush=True)