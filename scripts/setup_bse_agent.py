#!/usr/bin/env python3
"""
BSE Agent Setup Utility
Sets up a Bulgarian Stock Exchange analysis environment using the three AI agents:
- OpenHands for research
- OpenCode for architecture
- Aider for implementation
"""

import os
import json
import subprocess
import sys
from pathlib import Path

def setup_bse_environment():
    """Set up the BSE analysis environment."""
    print("Setting up Bulgarian Stock Exchange analysis environment...")
    
    # Create necessary directories
    bse_dir = Path.home() / ".hermes" / "bse_analysis"
    bse_dir.mkdir(parents=True, exist_ok=True)
    
    # Create subdirectories
    (bse_dir / "research").mkdir(exist_ok=True)
    (bse_dir / "architecture").mkdir(exist_ok=True)
    (bse_dir / "implementation").mkdir(exist_ok=True)
    (bse_dir / "data").mkdir(exist_ok=True)
    (bse_dir / "reports").mkdir(exist_ok=True)
    
    # Create a basic configuration file
    config = {
        "agent_setup": {
            "research": {
                "tool": "openhands",
                "agent_name": "bse-researcher",
                "model": "0f974885d5045d79ad56d539c5f8ee6cba2a1513",
                "tools": ["financial-data", "news-web-scraper", "regulatory-db"],
                "knowledge_base": str(bse_dir / "data")
            },
            "architecture": {
                "tool": "opencode",
                "agent_name": "bse-architect",
                "model": "0f974885d5045d79ad56d539c5f8ee6cba2a1513",
                "tools": ["lsp", "mcp"],
                "output_dir": str(bse_dir / "architecture")
            },
            "implementation": {
                "tool": "aider",
                "agent_name": "bse-developer",
                "model": "0f974885d5045d79ad56d539c5f8ee6cba2a1513",
                "focus_areas": ["smart-contracts", "trading-algorithms", "risk-models"],
                "output_dir": str(bse_dir / "implementation")
            }
        },
        "workflow": {
            "stages": ["research", "architecture", "implementation"],
            "data_sources": ["BSE", "FSC", "Bloomberg", "Reuters"],
            "update_frequency": "daily"
        }
    }
    
    config_file = bse_dir / "bse_config.json"
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"Configuration saved to {config_file}")
    
    # Create a sample README
    readme_content = f"""# BSE Analysis Environment

This environment is set up for analyzing the Bulgarian Stock Exchange using three AI agents:
- OpenHands: Research and data gathering
- OpenCode: Architecture and design
- Aider: Implementation and coding

## Directory Structure
- `research/`: For research notes, data collection, and analysis
- `architecture/`: For system designs, API specifications, and architectural diagrams
- `implementation/`: For code implementation, smart contracts, and trading algorithms
- `data/`: For raw data, datasets, and reference materials
- `reports/`: For generated reports and analysis outputs

## Configuration
See `bse_config.json` for the agent configuration.

## Usage
1. Start research: OpenHands to gather market data and news
2. Design architecture: OpenCode to create system architecture
3. Implement solutions: Aider to write code and smart contracts

## Commands
Research with OpenHands:
```bash
/home/stockwolfy/.local/bin/openhands --override-with-envs --headless -t "[ID: BSE-RESEARCHER] Research latest BSE market trends and regulatory changes" --always-approve
```

Architecture with OpenCode:
```bash
OPENAI_BASE_URL='http://127.0.0.1:8123/v1' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "[ID: BSE-ARCHITECT] Design a trading system architecture for BSE" --dangerously-skip-permissions
```

Implementation with Aider:
```bash
/app/bin/aider --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: BSE-DEVELOPER] Implement the BSE trading system based on the architecture" --yes
```
"""
    
    readme_file = bse_dir / "README.md"
    with open(readme_file, 'w') as f:
        f.write(readme_content)
    
    print(f"README created at {readme_file}")
    
    # Create a simple initialization script
    init_script = f"""#!/usr/bin/bash
# BSE Environment Initialization Script
export BSE_ANALYSIS_DIR="{bse_dir}"
echo "BSE Analysis Environment initialized at $BSE_ANALYSIS_DIR"
echo "To start research:"
echo "  /home/stockwolfy/.local/bin/openhands --override-with-envs --headless -t \"[ID: BSE-RESEARCHER] Research latest BSE market trends\" --always-approve"
"""
    
    init_file = bse_dir / "init_bse.sh"
    with open(init_file, 'w') as f:
        f.write(init_script)
    os.chmod(init_file, 0o755)
    
    print(f"Initialization script created at {init_file}")
    
    print("\nBSE Analysis Environment setup complete!")
    print(f"Base directory: {bse_dir}")
    print("Next steps:")
    print("1. Navigate to the directory: cd", bse_dir)
    print("2. Run the initialization script: ./init_bse.sh")
    print("3. Start using the agents for BSE analysis")

if __name__ == "__main__":
    setup_bse_environment()