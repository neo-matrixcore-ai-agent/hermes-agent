#!/usr/bin/env python3
"""Quickly generate a file from a normal-language description."""
import sys
sys.path.insert(0, '/home/stockwolfy/.hermes/.hermes.
'not wait
Actually we need correct path: /home/stockwolfy/.hermes/. Actually we already have it.

Let's rewrite correctly.


</think>
<tool_call>
<function=write_file>
<parameter=content>
#!/usr/bin/env python3
"""Quickly generate a file from a natural‑language description."""
import sys
sys.path.insert(0, '/home/stockwolfy/.hermes/utils')
from codex_wrapper import run_codex_for_agent

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: codex_generate.py <agent_id> '<description>' [output_file]")
        sys.exit(1)
    agent = sys.argv[1]
    desc  = sys.argv[2]
    out   = sys.argv[3] if len(sys.argv) > 3 else None

    # Ask Checkout to write the whole file content to stdout
    for chunk in run_codex_for_agent(agent, desc, mode="exec"):
        print(chunk, end="", flush=True)

    if out:
        # Not needed; user can redirect stdout
        pass