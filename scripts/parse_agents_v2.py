#!/usr/bin/env python3
"""
Improved script to parse agent markdown files and create a machine-readable JSON registry
for dynamic agent selection. This version fixes issues with capability extraction and
tool filtering.
"""

import os
import json
import re
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

def is_real_tool(tool_name: str) -> bool:
    """Determine if a string represents a real tool vs. markdown placeholder."""
    # Exclude common markdown artifacts and placeholders
    exclude_patterns = [
        r'^\[.*\]$',  # [ID: X], [OUTPUT_REQ], [PATH], [CONTEXT], etc.
        r'^<.*>$',    # <thought_process>, etc.
        r'^[A-Za-z_\-]+\.[a-zA-Z0-9_\-\.]+$',  # File references like file.md
        r'^[A-Za-z]+:_',  # Protocols like http:, https:,
        r'^.*\.md$',   # Markdown files
        r'^\$\{.*\}$', # Template variables
        r'^/',         # Paths starting with /
        r'^\\\\',      # Windows paths
        r'^\s*$',      # Empty or whitespace only
    ]
    
    # Check if it matches any exclude pattern
    for pattern in exclude_patterns:
        if re.match(pattern, tool_name.strip()):
            return False
    
    # Additional exclusions for specific known non-tools
    known_non_tools = {
        '[Y/N]', '[ID: MOUSE]', '[DATA NOT AVAILABLE]', '[OUTPUT_REQ]', 
        '[PATH]', '[CONTEXT]', '[COMMAND]', '[REJECTION]', '[TICKER]',
        '[DATE]', '[GRAH MAP]', '[SENTIMENT]', '[RATING]', 
        'mouse_cto_agent.md', 'agent.md', 'agents.md'
    }
    
    if tool_name in known_non_tools:
        return False
        
    # Must contain at least one letter to be considered a tool
    if not re.search(r'[a-zA-Z]', tool_name):
        return False
        
    # Exclude if it's mostly special characters or numbers
    if len(re.sub(r'[a-zA-Z]', '', tool_name)) > len(tool_name) * 0.5:
        return False
        
    return True

def extract_capabilities_improved(content: str) -> List[str]:
    """Extract capabilities using multiple strategies."""
    capabilities = []
    
    # Strategy 1: Look for SUPERPOWER section
    superpower_match = re.search(r'SUPERPOWER\s*\([^)]+\):\s*(.*?)(?=\n\n|\n#|\n##)', content, re.DOTALL | re.IGNORECASE)
    if superpower_match:
        superpower_text = superpower_match.group(1).strip()
        # Extract numbered items
        caps = re.findall(r'\d+\.\s*([^\n]+)', superpower_text)
        capabilities.extend([cap.strip() for cap in caps if cap.strip()])
    
    # Strategy 2: Look for bullet points or dash lists in capability-like sections
    # Look for sections that might contain capabilities
    capability_sections = re.findall(r'##\s*(?:CAPABILITIES?|SKILLS?|ABILITIES?|RESPONSIBILITIES?|FUNCTIONS?|WHAT\s+YOU\s+DO)[\s\S]*?(?=\n#{1,2}|\Z)', content, re.IGNORECASE)
    for section in capability_sections:
        # Extract bullet points
        bullets = re.findall(r'[\n\r]\s*[-*•]\s*([^\n]+)', section)
        capabilities.extend([bullet.strip() for bullet in bullets if bullet.strip() and len(bullet.strip()) > 10])
        
        # Extract numbered lists
        numbered = re.findall(r'[\n\r]\s*\d+\.\s*([^\n]+)', section)
        capabilities.extend([num.strip() for num in numbered if num.strip() and len(num.strip()) > 10])
    
    # Strategy 3: Look for specific capability patterns in the text
    capability_patterns = [
        r'(?:Responsible for|Responsibilities include|Duties include|You will|You are responsible for|Your role includes)\s*:?\s*([^\n]+)',
        r'(?:Key functions|Main tasks|Primary duties)\s*:?\s*([^\n]+)',
        r'(?:You\s+)(?:handle|manage|perform|conduct|execute|deliver|provide|create|develop|design|analyze|research|write|edit|review|test|deploy|maintain|optimize|implement)\s+([^\n]+)'
    ]
    
    for pattern in capability_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        capabilities.extend([match.strip() for match in matches if match.strip() and len(match.strip()) > 10])
    
    # Deduplicate and clean
    cleaned_caps = []
    seen = set()
    for cap in capabilities:
        # Clean up the capability text
        cap_clean = re.sub(r'\s+', ' ', cap.strip())
        if cap_clean and len(cap_clean) > 10 and cap_clean not in seen:
            seen.add(cap_clean)
            cleaned_caps.append(cap_clean)
    
    # Limit to reasonable number to avoid noise
    return cleaned_caps[:10] if cleaned_caps else []

def extract_role_improved(content: str) -> str:
    """Extract role using multiple strategies."""
    # Strategy 1: Look for explicit Role field
    role_match = re.search(r'\*\*Role:\*\*\s*([^\n]+)', content)
    if role_match:
        role = role_match.group(1).strip()
        if role and len(role) > 5:
            return role
    
    # Strategy 2: Look for other role indicators
    role_patterns = [
        r'You are\s+([^\n]+?)(?:\s*\n|\s*\*\*)',
        r'Your role is\s+([^\n]+?)(?:\s*\n|\s*\*\*)',
        r'Role:\s*([^\n]+?)(?:\s*\n|\s*\*\*)',
        r'Position:\s*([^\n]+?)(?:\s*\n|\s*\*\*)',
        r'Title:\s*([^\n]+?)(?:\s*\n|\s*\*\*)'
    ]
    
    for pattern in role_patterns:
        match = re.search(pattern, content, re.IGNORECASE)
        if match:
            role = match.group(1).strip()
            if role and len(role) > 5 and len(role) < 200:  # Reasonable length
                return role
    
    # Strategy 3: Extract from first sentence or two if they describe role
    lines = content.split('\n')
    for line in lines[:10]:  # Check first 10 lines
        line = line.strip()
        if line and not line.startswith('#') and len(line) > 10 and len(line) < 200:
            # Check if it looks like a role description
            if any(word in line.lower() for word in ['you are', 'your role', 'responsible', 'lead', 'chief', 'head', 'manager', 'director', 'officer', 'specialist', 'engineer', 'analyst']):
                return line
    
    return "Role not specified"

def extract_tools_improved(content: str) -> List[str]:
    """Extract tools and filter out non-real tools."""
    # Find all text in backticks
    potential_tools = re.findall(r'`([^`]+)`', content)
    
    # Filter to keep only real tools
    real_tools = []
    for tool in potential_tools:
        tool = tool.strip()
        if is_real_tool(tool):
            real_tools.append(tool)
    
    # Deduplicate
    return list(dict.fromkeys(real_tools))  # Preserves order while removing duplicates

def extract_languages_improved(content: str) -> List[str]:
    """Extract languages."""
    languages = []
    
    # Look for language mentions
    lang_patterns = [
        r'(?:language of thought and output|language|languages?)\s*:?\s*[\"\']?([^\"\',\n]+)[\"\']?',
        r'(?:speaks?|writes?|communicates?|operates?)\s+in\s+[\"\']?([^\"\',\n]+)[\"\']?',
        r'([A-Za-z]+(?:\s+[A-Za-z]+)*)\s+language'
    ]
    
    for pattern in lang_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        for match in matches:
            lang = match.strip()
            # Common language names
            if lang.lower() in ['english', 'bulgarian', 'bg', 'en', 'deutsch', 'german', 'francais', 'french', 'spanish', 'espanol', 'italian', 'italiano', 'portuguese', ' portugues', 'russian', 'russian', 'chinese', 'chinese', 'japanese', 'korean', 'arabic', 'dutch', 'polish', 'czech', ' hungarian', 'romanian']:
                if lang not in languages:
                    languages.append(lang)
    
    # Special case: explicitly stated language
    english_match = re.search(r'.*English.*[\"\']English[\"\'].*|.*English.*is.*the.*language.*|.*language.*is.*English.*', content, re.IGNORECASE)
    if english_match and 'English' not in languages:
        languages.append('English')
    
    bulgarian_match = re.search(r'.*Bulgarian.*[\"\']Bulgarian[\"\'].*|.*Bulgarian.*is.*the.*language.*|.*language.*is.*Bulgarian.*', content, re.IGNORECASE)
    if bulgarian_match and 'Bulgarian' not in languages:
        languages.append('Bulgarian')
    
    return languages if languages else ['English']  # Default to English

def extract_constraints_improved(content: str) -> List[str]:
    """Extract constraints and special rules."""
    constraints = []
    
    constraint_patterns = [
        r'\[NO\s+ESTIMATION\s+RULE\]',
        r'\[DATA\s+NOT\s+AVAILABLE\]',
        r'SILENCE\s+PROTOCOL',
        r'ZERO\s+TOLERANCE\s+FOR',
        r'MUST\s+NOT',
        r'SHALL\s+NOT',
        r'PROHIBITED\s+FROM',
        r'FORBIDDEN\s+TO',
        r'ABSOLUTELY\s+REQUIRED\s+TO',
        r'MUST\s+ALWAYS',
        r'NEVER\s+',
        r'ALWAYS\s+'
    ]
    
    for pattern in constraint_patterns:
        if re.search(pattern, content, re.IGNORECASE):
            # Extract the matched constraint
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                constraints.append(match.group(0))
    
    # Look for specific constraint phrases
    constraint_phrases = [
        r'If data is missing, you are strictly forbidden from estimating',
        r'If data is missing, the only acceptable answer is',
        r'You must not estimate',
        r'Do not estimate',
        r'Estimation is prohibited',
        r'Zero tolerance for',
        r'Must not',
        r'Shall not',
        r'Prohibited from',
        r'Forbidden to',
        r'Absolutely required to',
        r'Must always',
        r'Never ',
        r'Always '
    ]
    
    for phrase in constraint_phrases:
        if re.search(phrase, content, re.IGNORECASE):
            # Extract a bit more context around the phrase
            match = re.search(f'(.{{0,50}}{re.escape(phrase)}.{{0,50}})', content, re.IGNORECASE)
            if match:
                constraints.append(match.group(1).strip())
    
    return list(dict.fromkeys(constraints))  # Deduplicate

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
    
    # Extract role using improved method
    agent_data["role"] = extract_role_improved(content)
    
    # Extract reports to
    reports_match = re.search(r'You report directly to the (\w+)', content)
    if reports_match:
        agent_data["reports_to"] = reports_match.group(1)
    elif 'reports to' in content.lower():
        # Alternative pattern
        reports_alt = re.search(r'report[s]?\s+to\s+[:\s]*([^\n\.]+)', content, re.IGNORECASE)
        if reports_alt:
            agent_data["reports_to"] = reports_alt.group(1).strip()
    
    # Extract capabilities using improved method
    agent_data["capabilities"] = extract_capabilities_improved(content)
    
    # Extract tools using improved method
    agent_data["tools"] = extract_tools_improved(content)
    
    # Extract languages
    agent_data["languages"] = extract_languages_improved(content)
    
    # Extract constraints
    agent_data["constraints"] = extract_constraints_improved(content)
    
    # Extract required references
    refs_section = re.search(r'##\s*1\.\s*REQUIRED REFERENCE FILES.*?(?=\n##|\n#|\Z)', content, re.DOTALL | re.IGNORECASE)
    if refs_section:
        refs_text = refs_section.group(0)
        refs = re.findall(r'\d+\.\s*([^\n]+)', refs_text)
        agent_data["required_references"] = [ref.strip() for ref in refs if ref.strip()]
    
    # Extract SOPs
    sops_section = re.search(r'##\s*2\.\s*SOP\s*1:.*?(?=\n##|\n#|\Z)', content, re.DOTALL | re.IGNORECASE)
    if sops_section:
        sops_text = sops_section.group(0)
        # Find all SOP sections
        sop_matches = re.findall(r'\*\*SOP\s*\d+:.*?\*\*(.*?)(?=\n\*\*SOP|\n##|\n#|\Z)', sops_text, re.DOTALL)
        agent_data["sops"] = [sop.strip() for sop in sop_matches if sop.strip()]
    
    # Extract output format
    output_match = re.search(r'Output\s*Format:.*?(?=\n\n|\n#|\n##)', content, re.DOTALL | re.IGNORECASE)
    if output_match:
        agent_data["output_format"] = output_match.group(0).replace('Output Format:', '').replace('output format:', '').strip()
    
    return agent_data

def main():
    """Main function to parse all agent files and create JSON registry."""
    # Fixed the typo here
    agents_dir = Path("/home/stockwolfy/.hermes/agents")
    registry = {
        "version": "2.0",  # Updated version for improved parser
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
            # Only add if we got meaningful data
            if agent_data["name"] or agent_data["role"] or agent_data["capabilities"] or agent_data["tools"]:
                registry["agents"].append(agent_data)
                print(f"Parsed: {agent_data['name'] or 'Unknown'} ({agent_data['id'] or 'no-id'})")
                # Shortened output while keeping essential information
                if agent_data['role']:
                    role_preview = agent_data['role'][:50] + ('...' if len(agent_data['role']) > 50 else '')
                    print(f"  Role: {role_preview}")
                else:
                    print(f"  Role: [not found]")
                print(f"  Capabilities: {len(agent_data['capabilities'])} found")
                print(f"  Tools: {len(agent_data['tools'])} found")
            else:
                print(f"Skipped {agent_file} - no meaningful data extracted")
        except Exception as e:
            print(f"Error parsing {agent_file}: {e}")
            # Skip detailed traceback for cleaner output
    
    # Add timestamp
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
            "languages": agent["languages"],
            "constraints": agent["constraints"],
            "reports_to": agent["reports_to"]
        }
    
    lookup_path = agents_dir / "agent_lookup.json"
    with open(lookup_path, 'w', encoding='utf-8') as f:
        json.dump(lookup, f, indent=2, ensure_ascii=False)
    
    print(f"Lookup table written to: {lookup_path}")

if __name__ == "__main__":
    main()