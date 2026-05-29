#!/usr/bin/env python3
"""
Wrapper for Kilo CLI to use with local LLM endpoint (Nemotron 3 Super 120B).
Sets required environment variables to point to the local OpenAI-compatible API.
"""
import os
import sys
import subprocess

def main():
    # Path to the kilo binary installed in our custom node installation
    # We assume the node installation is at /home/stockwolfy/.hermes/node
    base_dir = '/home/stockwolfy/.hermes'
    node_bin_dir = os.path.join(base_dir, 'node', 'bin')
    kilo_bin = os.path.join(node_bin_dir, 'kilo')
    
    # Fallback: search in PATH
    if not os.path.isfile(kilo_bin):
        # Use which to find kilo
        result = subprocess.run(['which', 'kilo'], capture_output=True, text=True)
        kilo_bin = result.stdout.strip()
        if not kilo_bin:
            print("Error: Could not locate kilo binary.", file=sys.stderr)
            sys.exit(1)
    
    # Prepare environment variables for local LLM
    env = os.environ.copy()
    env['OPENAI_BASE_URL'] = 'http://127.0.0.1:8123/v1'
    # Any non-empty value works; the actual key is ignored by local endpoint
    env['OPENAI_API_KEY'] = 'not-needed-for-local'
    # Optionally set default model if desired (uncomment and adjust)
    # env['OPENAI_MODEL'] = 'nvidia/nemotron-3-super-120b'
    
    # Ensure our node bin directory is in PATH so that any node dependencies are found
    env['PATH'] = node_bin_dir + ':' + env.get('PATH', '')
    
    # Execute kilo with all passed arguments
    try:
        # Use subprocess.run to forward stdin/stdout/stderr
        result = subprocess.run([kilo_bin] + sys.argv[1:], env=env)
        sys.exit(result.returncode)
    except Exception as e:
        print(f"Failed to execute kilo: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()