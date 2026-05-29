#!/usr/bin/env python3
"""Run Codex’s review mode and print the comments."""
import sys
from hermes_tools.utils.codex_wrapper import run_codex_for_agent

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: codex_review.py <agent_id> <path_or_glob>")
        sys.exit(1)
    agent = sys.argv[1]
    target = sys.argv[2]

    for chunk in run_codex_for_agent(agent,
                                     f"Review {target}",
                                     mode="review"):
        print(chunk, end="", flush=True)