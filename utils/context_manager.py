"""
Context Management System for Agent Conversations
Implements a sliding window with summarization to manage token limits.
"""

import time
from typing import List, Dict, Any
from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str
    timestamp: float = field(default_factory=time.time)

class ContextManager:
    def __init__(self, max_tokens: int = 8000, summary_threshold: int = 6000):
        self.max_tokens = max_tokens
        self.summary_threshold = summary_threshold
        self.messages: List[Message] = []
        self.summary: str = ""
    
    def add_message(self, role: str, content: str):
        """ Add a new message to the context """
        self.messages.append(Message(role, content))
        self._manage_context()
    
    def _count_tokens(self, text: str) -> int:
        """ Simple token count approximation (split by spaces) """
        return len(text.split())
    
    def _get_total_tokens(self) -> int:
        """ Get total tokens in summary and messages """
        total = self._count_tokens(self.summary)
        for msg in self.messages:
            total += self._count_tokens(msg.content)
        return total
    
    def _manage_context(self):
        """ Manage context to stay within token limits """
        total_tokens = self._get_total_tokens()
        if total_tokens > self.summary_threshold:
            # Summarize older messages
            self._summarize_old_messages()
        if self._get_total_tokens() > self.max_tokens:
            # Trim excess messages
            self._trim_messages()
    
    def _summarize_old_messages(self):
        """ Summarize older messages to reduce token count """
        # For simplicity, we'll just keep the most recent messages and discard the rest
        # In a real implementation, we would use a summarization model
        # We'll keep the last 2 messages and summarize the rest into a brief summary
        if len(self.messages) > 2:
            # Keep the last 2 messages
            recent_messages = self.messages[-2:]
            old_messages = self.messages[:-2]
            
            # Create a summary of old messages (simplified)
            summary_parts = []
            for msg in old_messages:
                summary_parts.append(f"{msg.role}: {msg.content[:50]}...")
            self.summary = "Previous conversation summary: " + " ".join(summary_parts)
            
            # Update messages list
            self.messages = recent_messages
    
    def _trim_messages(self):
        """ Trim messages to fit within max_tokens """
        # Remove oldest messages until we are under the limit
        while self._get_total_tokens() > self.max_tokens and len(self.messages) > 0:
            self.messages.pop(0)
    
    def get_context(self) -> str:
        """ Get the current context as a string """
        context_parts = []
        if self.summary:
            context_parts.append(self.summary)
        for msg in self.messages:
            context_parts.append(f"{msg.role}: {msg.content}")
        return "\n".join(context_parts)
    
    def clear(self):
        """ Clear the context """
        self.messages = []
        self.summary = ""

# Example usage
if __name__ == "__main__":
    cm = ContextManager(max_tokens=1000, summary_threshold=800)
    cm.add_message("user", "Hello, how are you?")
    cm.add_message("assistant", "I am doing well, thank you. How can I assist you today?")
    cm.add_message("user", "I need help with a complex problem involving financial analysis of AAPL stock.")
    cm.add_message("assistant", "Sure, I can help you with that. Let's start by looking at the financial statements.")
    print("Current context:")
    print(cm.get_context())
    print(f"Total tokens (approx): {cm._get_total_tokens()}")