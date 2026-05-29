"""
Logging utility for Nemotron 3 usage tracking
"""

import json
import os
from datetime import datetime
from typing import Dict, Any

class UsageLogger:
    def __init__(self, log_file: str = None):
        if log_file is None:
            log_file = os.path.join(os.path.dirname(__file__), "..", "logs", "nemotron_usage.log")
        self.log_file = log_file
        # Ensure the log directory exists
        os.makedirs(os.path.dirname(self.log_file), exist_ok=True)
    
    def log_usage(self, agent_id: str, task_description: str, mode: str, budget: int, 
                  prompt_tokens: int, completion_tokens: int, total_tokens: int, 
                  response_time: float, success: bool = True, error: str = None):
        """
        Log usage statistics for a Nemotron 3 call.
        
        Args:
            agent_id: The agent identifier
            task_description: Description of the task
            mode: The mode used (ON, LOW_EFFORT, OFF)
            budget: The budget used (for ON mode)
            prompt_tokens: Number of tokens in the prompt
            completion_tokens: Number of tokens in the completion
            total_tokens: Total tokens used
            response_time: Time taken for the response in seconds
            success: Whether the call was successful
            error: Error message if any
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent_id": agent_id,
            "task_description": task_description[:100],  # Truncate for brevity
            "mode": mode,
            "budget": budget,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": total_tokens,
            "response_time_seconds": response_time,
            "success": success,
            "error": error
        }
        
        # Append to log file
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    def get_recent_usage(self, limit: int = 100) -> list:
        """ Get recent usage logs """
        if not os.path.exists(self.log_file):
            return []
        with open(self.log_file, 'r') as f:
            lines = f.readlines()
        # Return the last 'limit' lines
        return [json.loads(line) for line in lines[-limit:]]

# Global logger instance
usage_logger = UsageLogger()

def log_nemotron_usage(agent_id: str, task_description: str, mode: str, budget: int, 
                       prompt_tokens: int, completion_tokens: int, total_tokens: int, 
                       response_time: float, success: bool = True, error: str = None):
    """ Convenience function to log usage """
    usage_logger.log_usage(agent_id, task_description, mode, budget, prompt_tokens, completion_tokens, total_tokens, response_time, success, error)