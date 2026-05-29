#!/usr/bin/env python3
"""
Script to parse agent markdown files and create a machine-readable JSON registry
for dynamic agent selection.
"""

import os
import json
import re
from pathlib import Path
from typing import Dict, List, Any

def parse_agent_file(filepath: str) -> Dict[str, Any]:
    """Parse a single agent markdown file and extract structured data."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Initialize agent data structure
    agent_data = {
        "name": "",
        "id": "",
        "role": "",
        "reports_to": "",
        "capabilities": [],
        "required_references": [],
        "sops": [],
        "output_format": "",
        "tools": [],
        "languages": [],
        "constraints": [],
        "file_path": filepath
    }
    
    # Extract name and ID from header
    name_match = re.search(r'^# SUB-AGENT: (.+?)\s*\(', content)
    if name_match:
        agent_data["name"] = name_match.group(1).strip()
    
    id_match = re.search(r'\*\*ID:\*\* `(.*?)`', content)
    if id_match:
        agent_data["id"] = id_match.group(1)
    
    # Extract role
    role_match = re.search(r'\*\*Role:\*\* (.+)', content)
    if role_match:
        agent_data["role"] = role_match.group(1).strip()
    
    # Extract reports to
    reports_match = re.search(r'You report directly to the (\w+)', content)
    if reports_match:
        agent_data["reports_to"] = reports_match.group(1)
    
    # Extract capabilities/superpowers
    superpower_match = re.search(r'SUPERPOWER \((.*?)\):(.*?)(?=\n\n|\n#|\n##)', content, re.DOTALL)
    if superpower_match:
        capabilities_text = superpower_match.group(2).strip()
        # Extract numbered items
        caps = re.findall(r'\d+\.\s*([^\n]+)', capabilities_text)
        agent_data["capabilities"] = [cap.strip() for cap in caps]
    
    # Extract tools from capabilities
    tool_matches = re.findall(r'`([^`]+)`', content)
    agent_data["tools"] = list(set(tool_matches))  # Remove duplicates
    
    # Extract required references
    refs_section = re.search(r'## 1\. REQUIRED REFERENCE FILES.*?(?=\n##|\n#|\Z)', content, re.DOTALL)
    if refs_section:
        refs_text = refs_section.group(0)
        refs = re.findall(r'\d+\.\s*([^\n]+)', refs_text)
        agent_data["required_references"] = [ref.strip() for ref in refs]
    
    # Extract SOPs
    sops_section = re.search(r'## 2\. SOP 1:.*?(?=\n##|\n#|\Z)', content, re.DOTALL)
    if sops_section:
        sops_text = sops_section.group(0)
        # Find all SOP sections
        sop_matches = re.findall(r'\*\*SOP \d+:.*?\*\*(.*?)(?=\n\*\*SOP|\n##|\n#|\Z)', sops_text, re.DOTALL)
        agent_data["sops"] = [sop.strip() for sop in sop_matches if sop.strip()]
    
    # Extract output format
    output_match = re.search(r'Output Format:.*?(?=\n\n|\n#|\n##)', content, re.DOTALL)
    if output_match:
        agent_data["output_format"] = output_match.group(0).replace('Output Format:', '').strip()
    
    # Extract languages
    lang_match = re.search(r'core language of thought and output is strictly \*\*(.*?)\*\*', content)
    if lang_match:
        agent_data["languages"] = [lang_match.group(1)]
    
    # Extract constraints (like no estimation rule)
    constraints = []
    no_estimation = re.search(r'\[NO ESTIMATION RULE\]', content)
    if no_estimation:
        constraints.append("NO_ESTIMATION_RULE")
    
    silence_protocol = re.search(r'SILENCE PROTOCOL', content)
    if silence_protocol:
        constraints.append("SILENCE_PROTOCOL")
    
    agent_data["constraints"] = constraints
    
    return agent_data

def main():
    """Main function to parse all agent files and create JSON registry."""
    agents_dir = Path("/home/stockwolfy/.hermes/agents")
    registry = {
        "version": "1.0",
        "last_updated": "",
        "agents": []
    }
    
    # Find all agent markdown files
    agent_files = []
    for root, dirs, files in os.walk(agents_dir):
        for file in files:
            if file.endswith(".md") and file != "AGENT REGISTRY.md":
                agent_files.append(Path(root) / file)
    
    print(f"Found {len(agent_files)} agent files to process")
    
    # Parse each file
    for agent_file in agent_files:
        try:
            agent_data = parse_agent_file(str(agent_file))
            registry["agents"].append(agent_data)
            print(f"Parsed: {agent_data['name']} ({agent_data['id']})")
        except Exception as e:
            print(f"Error parsing {agent_file}: {e}")
    
    # Add timestamp
    from datetime import datetime
    registry["last_updated"] = datetime.now().isoformat()
    
    # Write JSON registry
    output_path = agents_dir / "agent_registry.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)
    
    print(f"\nRegistry written to: {output_path}")
    print(f"Total agents processed: {len(registry['agents'])}")
    
    # Also create a simplified lookup version for quick access
    lookup = {}
    for agent in registry["agents"]:
        lookup[agent["id"]] = {
            "name": agent["name"],
            "role": agent["role"],
            "capabilities": agent["capabilities"],
            "tools": agent["tools"],
            "reports_to": agent["reports_to"]
        }
    
    lookup_path = agents_dir / "agent_lookup.json"
    with open(lookup_path, 'w', encoding='utf-8') as f:
        json.dump(lookup, f, indent=2, ensure_ascii=False)
    
    print(f"Lookup table written to: {lookup_path}")

if __name__ == "__main__":
    main()