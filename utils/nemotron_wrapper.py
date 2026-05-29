"""
Nemotron 3 Wrapper for Matrix Agents
Provides a unified interface to call Nemotron 3 with optimal settings per agent and task.
"""

import os
import json
import time
from typing import Tuple, Optional, Generator
from openai import OpenAI
from .usage_logger import log_nemotron_usage

# Initialize the OpenAI client for NVIDIA NIM endpoint
def get_nemotron_client():
    """ Initialize and return the Nemotron 3 client """
    api_key = os.getenv("NVIDIA_API_KEY")
    if not api_key:
        raise ValueError("NVIDIA_API_KEY environment variable not set")
    
    return OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key
    )

# Load recommendations from JSON file
def load_recommendations():
    """ Load agent recommendations from JSON file """
    recommendations_path = os.path.join(os.path.dirname(__file__), "agent_recommendations.json")
    with open(recommendations_path, 'r') as f:
        return json.load(f)

RECOMMENDATIONS = load_recommendations()

def get_recommendation(agent_id: str, task_description: str) -> Tuple[str, Optional[int]]:
    """
    Determine the optimal mode and budget for a given agent and task.
    
    Args:
        agent_id: The agent identifier (e.g., 'morpheus', 'ghost')
        task_description: Description of the task to be performed
    
    Returns:
        Tuple of (mode, budget) where mode is one of "ON", "LOW_EFFORT", "OFF"
        and budget is an integer for ON mode or None otherwise
    """
    # Get base recommendation for the agent
    agent_info = RECOMMENDATIONS.get(agent_id.lower())
    if agent_info is None:
        # Default to low effort if agent not found
        base_mode = "LOW_EFFORT"
        base_budget = None
    else:
        base_mode = agent_info["mode"]
        base_budget = agent_info["base_budget"]  # Could be null
    
    # If the base mode is not ON, we might still upgrade to ON for complex tasks
    lower_task = task_description.lower()
    
    # Keywords that suggest need for deeper reasoning
    complex_keywords = [
        "analyze", "analysis", "strategy", "strategic", "plan", "planning", 
        "design", "architecture", "debug", "troubleshoot", "investigate",
        "evaluate", "assess", "optimize", "optimization", "compare", "comparison",
        "create", "creation", "generate", "synthesize", "formulate", "develop",
        "derive", "prove", "proof", "theorem", "algorithm", "complex", "complexity"
    ]
    
    # Check if task contains complex keywords
    is_complex = any(keyword in lower_task for keyword in complex_keywords)
    
    # Adjust based on task complexity
    if base_mode == "OFF":
        # For agents that normally use OFF, upgrade to LOW_EFFORT or ON for complex tasks
        if is_complex:
            return ("LOW_EFFORT", None)
        else:
            return ("OFF", None)
    elif base_mode == "LOW_EFFORT":
        # For agents that normally use LOW_EFFORT, upgrade to ON for complex tasks
        if is_complex:
            return ("ON", base_budget or 2048)  # Use base budget or default (if base_budget is None, use 2048)
        else:
            return ("LOW_EFFORT", None)
    else:  # base_mode is "ON"
        # For agents that normally use ON, adjust budget based on task
        if is_complex:
            # Increase budget for complex tasks
            if base_budget is None:
                base_budget = 2048  # Default if no base budget
            adjusted_budget = int(base_budget * 1.5)
            if adjusted_budget > 16384:
                adjusted_budget = 16384
            return ("ON", adjusted_budget)
        else:
            # For simple tasks, we might reduce budget or use LOW_EFFORT
            simple_keywords = ["status", "check", "get", "fetch", "list", "show", "view"]
            is_simple = any(keyword in lower_task for keyword in simple_keywords)
            if is_simple and base_budget is not None and base_budget > 2048:
                # For simple tasks, we can use lower budget
                new_budget = base_budget // 2
                if new_budget < 256:
                    new_budget = 256
                return ("ON", new_budget)
            else:
                return ("ON", base_budget)

def call_nemotron_for_agent(agent_id: str, task_description: str, context: str = "") -> Generator[str, None, None]:
    """
    Call Nemotron 3 with optimal settings for the given agent and task.
    Returns a generator that yields response chunks (strings) and logs usage upon completion.
    
    Args:
        agent_id: The agent identifier
        task_description: Description of the task
        context: Additional context to include in the prompt
    
    Yields:
        String chunks of the response
    """
    client = get_nemotron_client()
    mode, budget = get_recommendation(agent_id, task_description)
    
    # Prepare the extra_body based on mode
    extra_body = {}
    if mode == "ON":
        extra_body["chat_template_kwargs"] = {"enable_thinking": True}
        if budget is not None:
            extra_body["reasoning_budget"] = budget
    elif mode == "LOW_EFFORT":
        extra_body["chat_template_kwargs"] = {"enable_thinking": True, "low_effort": True}
    else:  # OFF
        extra_body["chat_template_kwargs"] = {"enable_thinking": False}
    
    # Construct the full prompt
    full_prompt = f"{context}\n\nTask: {task_description}".strip()
    if not full_prompt:
        full_prompt = task_description
    
    # Make the API call
    stream = client.chat.completions.create(
        model="private/nvidia/nemotron-3-super-120b-a12b",
        messages=[{"role": "user", "content": full_prompt}],
        temperature=1.0,
        top_p=0.95,
        max_tokens=8192,
        stream=True,
        extra_body=extra_body
    )
    
    # Define a generator that wraps the stream and logs usage when done
    def logged_stream():
        start_time = time.time()
        full_response = ""
        try:
            for chunk in stream:
                # Extract content from chunk
                content = chunk.choices[0].delta.content if chunk.choices and chunk.choices[0].delta else ""
                full_response += content
                yield content
        except Exception as e:
            # If there's an error, log it and re-raise
            end_time = time.time()
            response_time = end_time - start_time
            # Calculate tokens (approximate) from what we have
            prompt_tokens = len(full_prompt.split())
            completion_tokens = len(full_response.split())
            total_tokens = prompt_tokens + completion_tokens
            log_nemotron_usage(
                agent_id=agent_id,
                task_description=task_description,
                mode=mode,
                budget=budget,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                response_time=response_time,
                success=False,
                error=str(e)
            )
            raise
        else:
            # Successfully finished streaming
            end_time = time.time()
            response_time = end_time - start_time
            # Calculate tokens (approximate)
            prompt_tokens = len(full_prompt.split())
            completion_tokens = len(full_response.split())
            total_tokens = prompt_tokens + completion_tokens
            log_nemotron_usage(
                agent_id=agent_id,
                task_description=task_description,
                mode=mode,
                budget=budget,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                response_time=response_time,
                success=True
            )
    
    return logged_stream()

# Example usage (for testing):
if __name__ == "__main__":
    # Example: Morpheus doing deep analysis
    print("Recommendation for morpheus:", get_recommendation("morpheus", "Perform a deep financial analysis of AAPL"))
    print("Recommendation for rat:", get_recommendation("rat", "Get status of server"))  # Non-existent agent
    
    # Example of using the wrapper (uncomment to test)
    # gen = call_nemotron_for_agent("morpheus", "Perform a deep financial analysis of AAPL", "Context: User wants to know if AAPL is undervalued")
    # for chunk in gen:
    #     print(chunk, end="", flush=True)
    # print("\n--- End of response ---")