#!/usr/bin/env python3
"""
Agent Selection and Recommendation System
Provides dynamic agent selection based on task requirements,
collaboration suggestions, and workflow recommendations.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Set, Tuple, Optional
import re

class AgentSelector:
    def __init__(self, registry_path: str = "/home/stockwolfy/.hermes/agents/agent_registry.json"):
        """Initialize the agent selector with the registry."""
        self.registry_path = Path(registry_path)
        self.agents = self._load_agents()
        self.label_map = self._create_label_map()
    
    def _load_agents(self) -> List[Dict]:
        """Load agents from the JSON registry."""
        try:
            with open(self.registry_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('agents', [])
        except FileNotFoundError:
            print(f"Registry file not found: {self.registry_path}")
            return []
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return []
    
    def _create_label_map(self) -> Dict[str, str]:
        """Create a mapping from agent IDs to names for easier reference."""
        label_map = {}
        for agent in self.agents:
            agent_id = agent.get('id', '')
            name = agent.get('name', '')
            if agent_id and name:
                label_map[agent_id] = name
        return label_map
    
    def find_agents_by_tool(self, tool_name: str) -> List[Dict]:
        """Find all agents that use a specific tool."""
        matching_agents = []
        for agent in self.agents:
            tools = agent.get('tools', [])
            if tool_name in tools:
                matching_agents.append(agent)
        return matching_agents
    
    def find_agents_by_capability(self, capability_keyword: str) -> List[Dict]:
        """Find agents whose capabilities contain a specific keyword."""
        matching_agents = []
        keyword_lower = capability_keyword.lower()
        for agent in self.agents:
            capabilities = agent.get('capabilities', [])
            for capability in capabilities:
                if keyword_lower in capability.lower():
                    matching_agents.append(agent)
                    break
        return matching_agents
    
    def find_agents_by_language(self, language: str) -> List[Dict]:
        """Find agents that work in a specific language."""
        matching_agents = []
        for agent in self.agents:
            languages = agent.get('languages', [])
            if language in languages:
                matching_agents.append(agent)
        return matching_agents
    
    def find_agent_by_id(self, agent_id: str) -> Optional[Dict]:
        """Find a specific agent by its ID."""
        for agent in self.agents:
            if agent.get('id') == agent_id:
                return agent
        return None
    
    def get_agent_name(self, agent_id: str) -> str:
        """Get the display name for an agent ID."""
        return self.label_map.get(agent_id, agent_id)
    
    def recommend_agent_for_task(self, task_description: str) -> List[Dict]:
        """
        Recommend the best agent(s) for a given task description.
        Uses keyword matching against capabilities and tools.
        """
        task_lower = task_description.lower()
        scored_agents = []
        
        # Keywords to look for in task description
        task_keywords = {
            'financial': ['financial', 'stock', 'market', 'investment', 'analysis', 'valuation'],
            'research': ['research', 'search', 'scrape', 'data', 'information', 'gather'],
            'content': ['content', 'write', 'article', 'blog', 'post', 'copy'],
            'translation': ['translate', 'language', 'bulgarian', 'english', 'localize'],
            'social': ['social', 'media', 'post', 'twitter', 'x', 'facebook', 'instagram', 'linkedin'],
            'video': ['video', 'youtube', 'script', 'thumbnail', 'title'],
            'design': ['design', 'presentation', 'slide', 'visual', 'graphic', 'layout'],
            'development': ['develop', 'code', 'program', 'software', 'application', 'feature'],
            'frontend': ['frontend', 'frontend', 'ui', 'ux', 'interface', 'react'],
            'backend': ['backend', 'api', 'server', 'database', 'endpoint'],
            'devops': ['devops', 'deploy', 'ci/cd', 'pipeline', 'infrastructure'],
            'security': ['security', 'secure', 'auth', 'encryption', 'vulnerability'],
            'ai': ['ai', 'artificial intelligence', 'machine learning', 'model', 'llm'],
            'automation': ['automate', 'automation', 'workflow', 'process', 'script'],
            'analysis': ['analyze', 'analysis', 'report', 'metrics', 'kpi'],
            'strategy': ['strategy', 'strategic', 'planning', 'roadmap', 'vision']
        }
        
        # Score each agent based on keyword matches
        for agent in self.agents:
            score = 0
            matched_keywords = []
            
            # Check capabilities
            capabilities = ' '.join(agent.get('capabilities', [])).lower()
            tools = ' '.join(agent.get('tools', [])).lower()
            role = agent.get('role', '').lower()
            
            searchable_text = f"{capabilities} {tools} {role}"
            
            for category, keywords in task_keywords.items():
                for keyword in keywords:
                    if keyword in task_lower and keyword in searchable_text:
                        score += 1
                        matched_keywords.append(keyword)
            
            if score > 0:
                scored_agents.append({
                    'agent': agent,
                    'score': score,
                    'matched_keywords': matched_keywords
                })
        
        # Sort by score descending
        scored_agents.sort(key=lambda x: x['score'], reverse=True)
        
        # Return top recommendations
        top_agents = [item['agent'] for item in scored_agents[:3]]  # Top 3
        return top_agents
    
    def suggest_collaboration(self, primary_task: str, secondary_task: str = None) -> Dict:
        """
        Suggest agent collaboration for complex tasks.
        Returns primary agent and suggested collaborators.
        """
        primary_agents = self.recommend_agent_for_task(primary_task)
        
        if not primary_agents:
            return {"error": "No suitable primary agent found"}
        
        primary_agent = primary_agents[0]  # Best match
        
        collaboration = {
            "primary_agent": {
                "name": self.get_agent_name(primary_agent['id']),
                "id": primary_agent['id'],
                "role": primary_agent.get('role', ''),
                "capabilities": primary_agent.get('capabilities', []),
                "tools": primary_agent.get('tools', [])
            },
            "suggested_collaborators": [],
            "collaboration_pattern": "sequential"  # Default assumption
        }
        
        # If secondary task provided, find agents for it
        if secondary_task:
            secondary_agents = self.recommend_agent_for_task(secondary_task)
            for agent in secondary_agents[:2]:  # Top 2 secondary agents
                if agent['id'] != primary_agent['id']:  # Avoid duplicate
                    collaboration["suggested_collaborators"].append({
                        "name": self.get_agent_name(agent['id']),
                        "id": agent['id'],
                        "role": agent.get('role', ''),
                        "capabilities": agent.get('capabilities', []),
                        "tools": agent.get('tools', [])
                    })
        
        # Suggest natural collaborators based on known patterns
        # Example: Financial analysts often work with translators for localization
        primary_id = primary_agent['id']
        if 'analyst' in primary_id.lower():
            # Look for translator agents
            translators = self.find_agents_by_capability('translate')
            for translator in translators:
                if translator['id'] != primary_id:
                    collaboration["suggested_collaborators"].append({
                        "name": self.get_agent_name(translator['id']),
                        "id": translator['id'],
                        "role": translator.get('role', ''),
                        "capabilities": translator.get('capabilities', []),
                        "tools": translator.get('tools', []),
                        "reason": "Localization/Bulgarian translation needed for financial content"
                    })
        
        # Example: Content writers often work with designers
        if 'writer' in primary_id.lower() or 'ghost' in primary_id.lower():
            designers = self.find_agents_by_capability('design')
            for designer in designers:
                if designer['id'] != primary_id:
                    collaboration["suggested_collaborators"].append({
                        "name": self.get_agent_name(designer['id']),
                        "id": designer['id'],
                        "role": designer.get('role', ''),
                        "capabilities": designer.get('capabilities', []),
                        "tools": designer.get('tools', []),
                        "reason": "Visual design/presentation needed for content"
                    })
        
        return collaboration
    
    def generate_workflow_recommendation(self, task_description: str) -> Dict:
        """
        Generate a recommended workflow for completing a task.
        Includes agent selection, suggested sequence, and tool recommendations.
        """
        # Get primary agent recommendation
        primary_agents = self.recommend_agent_for_task(task_description)
        
        if not primary_agents:
            return {"error": "No suitable agent found for task"}
        
        primary_agent = primary_agents[0]
        
        # Analyze task for potential subtasks
        subtasks = self._identify_subtasks(task_description)
        
        workflow = {
            "task_description": task_description,
            "primary_agent": {
                "name": self.get_agent_name(primary_agent['id']),
                "id": primary_agent['id'],
                "role": primary_agent.get('role', ''),
                "estimated_effort": self._estimate_effort(primary_agent, task_description)
            },
            "subtasks": [],
            "agent_sequence": [],
            "tool_recommendations": list(set(primary_agent.get('tools', []))),
            "estimated_total_time": "To be determined based on subtasks",
            "quality_checkpoints": self._get_quality_checkpoints(primary_agent)
        }
        
        # Add subtask recommendations if identified
        if subtasks:
            for subtask in subtasks:
                subtask_agents = self.recommend_agent_for_task(subtask)
                if subtask_agents:
                    workflow["subtasks"].append({
                        "description": subtask,
                        "recommended_agent": {
                            "name": self.get_agent_name(subtask_agents[0]['id']),
                            "id": subtask_agents[0]['id'],
                            "role": subtask_agents[0].get('role', '')
                        }
                    })
            
            # Create sequence: primary -> subtasks
            workflow["agent_sequence"] = [
                {"agent": self.get_agent_name(primary_agent['id']), "role": "primary"}
            ]
            for subtask in workflow["subtasks"]:
                workflow["agent_sequence"].append({
                    "agent": subtask["recommended_agent"]["name"],
                    "role": f"subtask: {subtask['description']}"
                })
        else:
            # Simple single-agent task
            workflow["agent_sequence"] = [
                {"agent": self.get_agent_name(primary_agent['id']), "role": "primary"}
            ]
        
        return workflow
    
    def _identify_subtasks(self, task_description: str) -> List[str]:
        """Identify potential subtasks in a task description."""
        subtasks = []
        task_lower = task_description.lower()
        
        # Common subtask patterns in financial/content workflows
        if 'financial' in task_lower or 'stock' in task_lower or 'investment' in task_lower:
            if 'report' in task_lower or 'analysis' in task_lower:
                subtasks.append("Data collection and verification")
                subtasks.append("Financial analysis and valuation")
                if 'bulgarian' in task_lower or 'translation' in task_lower:
                    subtasks.append("Translation to Bulgarian")
                if 'presentation' in task_lower or 'slide' in task_lower:
                    subtasks.append("Presentation design and formatting")
        
        if 'content' in task_lower or 'article' in task_lower or 'blog' in task_lower:
            if 'research' in task_lower:
                subtasks.append("Topic research and fact gathering")
            if 'write' in task_lower or 'draft' in task_lower:
                subtasks.append("Content writing and drafting")
            if 'edit' in task_lower or 'review' in task_lower:
                subtasks.append("Content editing and proofreading")
            if 'publish' in task_lower or 'post' in task_lower:
                subtasks.append("Publishing and distribution")
        
        if 'video' in task_lower or 'youtube' in task_lower:
            if 'script' in task_lower:
                subtasks.append("Video script writing")
            if 'edit' in task_lower:
                subtasks.append("Video editing")
            if 'thumbnail' in task_lower:
                subtasks.append("Thumbnail design")
            if 'upload' in task_lower or 'publish' in task_lower:
                subtasks.append("Video upload and metadata optimization")
        
        return subtasks
    
    def _estimate_effort(self, agent: Dict, task_description: str) -> str:
        """Estimate effort level for an agent on a task."""
        # Simple heuristic based on task complexity indicators
        task_lower = task_description.lower()
        complexity_indicators = ['comprehensive', 'detailed', 'full', 'complete', 'end-to-end']
        simple_indicators = ['quick', 'simple', 'brief', 'summary', 'overview']
        
        complexity_score = sum(1 for indicator in complexity_indicators if indicator in task_lower)
        simplicity_score = sum(1 for indicator in simple_indicators if indicator in task_lower)
        
        if complexity_score > simplicity_score:
            return "High"
        elif simplicity_score > complexity_score:
            return "Low"
        else:
            return "Medium"
    
    def _get_quality_checkpoints(self, agent: Dict) -> List[str]:
        """Get quality checkpoints based on agent's known practices."""
        checkpoints = []
        
        # Check for known quality practices in agent description
        role = agent.get('role', '').lower()
        capabilities = ' '.join(agent.get('capabilities', [])).lower()
        
        if 'quality' in role or 'quality' in capabilities:
            checkpoints.append("Quality assurance review")
        
        if 'validation' in capabilities or 'verify' in capabilities:
            checkpoints.append("Data validation and verification")
        
        if 'review' in capabilities:
            checkpoints.append("Peer review or cross-check")
        
        if 'test' in capabilities:
            checkpoints.append("Testing and verification")
        
        # Add standard checkpoints if none found
        if not checkpoints:
            checkpoints = ["Output validation", "Requirement compliance check"]
        
        return checkpoints

def main():
    """Demo the agent selection system."""
    selector = AgentSelector()
    
    print("=== Agent Selection System Demo ===\n")
    
    # Example 1: Find agents by tool
    print("1. Agents that use mcp-sentiment-analyzer:")
    sentiment_agents = selector.find_agents_by_tool('mcp-sentiment-analyzer')
    for agent in sentiment_agents:
        print(f"   - {selector.get_agent_name(agent['id'])}: {agent.get('role', '')[:50]}...")
    print()
    
    # Example 2: Find agents by capability
    print("2. Agents with translation capabilities:")
    translation_agents = selector.find_agents_by_capability('translate')
    for agent in translation_agents:
        print(f"   - {selector.get_agent_name(agent['id'])}: {agent.get('role', '')[:50]}...")
    print()
    
    # Example 3: Recommend agent for a task
    print("3. Recommended agent for: 'Analyze financial stock data and create Bulgarian report'")
    recommended = selector.recommend_agent_for_task("Analyze financial stock data and create Bulgarian report")
    if recommended:
        agent = recommended[0]
        print(f"   Primary: {selector.get_agent_name(agent['id'])}")
        print(f"   Role: {agent.get('role', '')}")
        print(f"   Tools: {', '.join(agent.get('tools', []))}")
    print()
    
    # Example 4: Suggest collaboration
    print("4. Collaboration suggestion for financial analysis + translation:")
    collaboration = selector.suggest_collaboration(
        "Analyze financial stock data", 
        "Translate financial report to Bulgarian"
    )
    print(f"   Primary: {collaboration['primary_agent']['name']}")
    print(f"   Role: {collaboration['primary_agent']['role']}")
    print("   Suggested Collaborators:")
    for collab in collaboration['suggested_collaborators']:
        print(f"   - {collab['name']}: {collab['role']} ({collab.get('reason', '')})")
    print()
    
    # Example 5: Generate workflow recommendation
    print("5. Workflow recommendation for: 'Create a comprehensive financial analysis report in Bulgarian with presentation'")
    workflow = selector.generate_workflow_recommendation("Create a comprehensive financial analysis report in Bulgarian with presentation")
    print(f"   Task: {workflow['task_description']}")
    print(f"   Primary Agent: {workflow['primary_agent']['name']}")
    print(f"   Estimated Effort: {workflow['primary_agent']['estimated_effort']}")
    print("   Agent Sequence:")
    for step in workflow['agent_sequence']:
        print(f"   - {step['agent']} ({step['role']})")
    print("   Tool Recommendations:")
    for tool in workflow['tool_recommendations'][:5]:  # Show first 5
        print(f"   - {tool}")
    if len(workflow['tool_recommendations']) > 5:
        print(f"   ... and {len(workflow['tool_recommendations']) - 5} more")
    print("   Quality Checkpoints:")
    for checkpoint in workflow['quality_checkpoints']:
        print(f"   - {checkpoint}")

if __name__ == "__main__":
    main()