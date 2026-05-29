#!/usr/bin/env python3
"""
Thin wrapper that makes the OpenAI CLI (`codex`) behave like the other
agent wrappers in the Matrix.

Usage (called by the Swarm or a manual script):
    from utils.codex_wrapper import run_codex_for_agent
    for chunk in run_codex_for_agent(agent_id, task_description):
        print(chunk, end="", flush=True)
"""

import subprocess
import os
import sys
from typing import Generator

# ----------------------------------------------------------------------
# Helper – build the environment that points Codex at our local Nemotron
# ----------------------------------------------------------------------
def _codex_env():
    env = os.environ.copy()
    # Force the CLI to use the local endpoint and the model hash we use everywhere.
    env["OPENAI_BASE_URL"] = "http://127.0.0.1:8123/v1"
    env["OPENAI_API_KEY"]   = "none"
    # Optional: force the model explicitly (the CLI also reads this from ~/.codex/config.toml)
    env["CODEX_MODEL"]      = "0f974885d5045d79ad56d539c5f8ee6cba2a1513"
    return env

# ----------------------------------------------------------------------
# Core function – returns a generator that yields stdout chunks.
# ----------------------------------------------------------------------
def run_codex_for_agent(agent_id: str, task: str,
                        *, mode: str = "exec",
                        extra_args: list[str] | None = None) -> Generator[str, None, None]:
    """
    Run a Codex sub‑command in a non‑interactive fashion and yield output line‑by‑line.

    Parameters
    ----------
    agent_id : str
        Identifier of the calling agent (used only for logging / tagging).
    task : str
        The natural‑language description of what Codex should do.
    mode : str
        One of ``exec``, ``edit``, ``review``, ``ask``, ``chat``.  Determines the CLI sub‑command.
    extra_args : list[str] | None
        Additional flags (e.g. ``["-s", "workspace-write"]``) to fine‑tune sandbox / behaviour.

    Yields
    ------
    str
        Chunks of Codex’s stdout (including the final answer).
    """
    if extra_args is None:
        extra_args = []

    # Build the command line
    cmd = ["codex", mode] + extra_args + [task]

    # Use Popen so we can stream output as it arrives.
    proc = subprocess.Popen(
        cmd,
        env=_codex_env(),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,   # merge stderr so we see any warnings
        text=True,
        bufsize=1,                  # line‑buffered
    )

    assert proc.stdout is not None
    for line in proc.stdout:
        yield line
    proc.wait()
    if proc.returncode != 0:
        yield f"\n[Codex exited with code {proc.returncode}]\n"

# ----------------------------------------------------------------------
# Simple CLI test when the file is executed directly.
# ----------------------------------------------------------------------
if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python codex_wrapper.py <agent_id> '<task>' [mode]")
        sys.exit(1)
    aid = sys.argv[1]
    task_text = sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "exec"
    for chunk in run_codex_for_agent(aid, task_text, mode=mode):
        print(chunk, end="", flush=True)