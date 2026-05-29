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