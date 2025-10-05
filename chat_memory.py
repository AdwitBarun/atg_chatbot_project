"""
Chat Memory Management with Sliding Window
Implements efficient conversation context management
"""

from collections import deque
from typing import List, Dict, Optional
import config
from model_loader import model_loader

class Message:
    """Represents a single message in the conversation"""

    def __init__(self, role: str, content: str):
        self.role = role  # "user" or "assistant"
        self.content = content.strip()

    def __str__(self) -> str:
        return f"{self.role}: {self.content}"

    def to_dict(self) -> Dict[str, str]:
        return {"role": self.role, "content": self.content}

class ChatMemory:
    """
    Manages conversation history with sliding window approach
    Optimized for token-aware context management
    """

    def __init__(self, window_size: int = config.WINDOW_SIZE):
        self.window_size = window_size
        self.messages = deque(maxlen=window_size * 2)  # user + bot pairs
        self.total_messages = 0

    def add_message(self, role: str, content: str) -> None:
        """Add a new message to the conversation history"""
        if not content.strip():
            return

        message = Message(role, content)
        self.messages.append(message)
        self.total_messages += 1

    def add_user_message(self, content: str) -> None:
        """Add a user message"""
        self.add_message("user", content)

    def add_bot_message(self, content: str) -> None:
        """Add a bot/assistant message"""
        self.add_message("assistant", content)

    def get_conversation_context(self) -> str:
        """
        Get formatted conversation context for the model
        Implements smart truncation to stay within token limits
        """
        if not self.messages:
            return ""

        # Convert messages to formatted string
        context_parts = []
        for message in self.messages:
            if message.role == "user":
                context_parts.append(f"User: {message.content}")
            else:
                context_parts.append(f"Assistant: {message.content}")

        # Join with newlines
        full_context = "\n".join(context_parts)

        # Check token count and truncate if necessary
        if model_loader.is_loaded():
            token_count = model_loader.count_tokens(full_context)

            # If too long, truncate from the beginning
            while token_count > config.MAX_CONTEXT_TOKENS - config.TOKEN_BUFFER and len(context_parts) > 2:
                context_parts.pop(0)  # Remove oldest message
                full_context = "\n".join(context_parts)
                token_count = model_loader.count_tokens(full_context)

        return full_context

    def get_messages_for_chat_template(self) -> List[Dict[str, str]]:
        """Get messages in format suitable for chat templates"""
        return [msg.to_dict() for msg in self.messages]

    def get_recent_messages(self, count: int = 4) -> List[Message]:
        """Get the most recent messages"""
        return list(self.messages)[-count:]

    def clear(self) -> None:
        """Clear all conversation history"""
        self.messages.clear()
        self.total_messages = 0

    def get_stats(self) -> Dict[str, int]:
        """Get memory statistics"""
        return {
            "current_messages": len(self.messages),
            "total_messages": self.total_messages,
            "window_size": self.window_size,
            "memory_usage": len(self.get_conversation_context())
        }

    def __len__(self) -> int:
        """Return number of messages in current window"""
        return len(self.messages)

    def __bool__(self) -> bool:
        """Return True if there are messages in memory"""
        return len(self.messages) > 0
    def get_intent_prefix(self, user_input: str) -> str:
        # Simple keyword-based intent detection to guide the model
        lower_text = user_input.lower()
        independence_keywords = ["independence", "independent", "freedom", "liberation", "when did", "date of"]
        capital_keywords = ["capital", "capital city", "where is", "what is the capital"]

        if any(kw in lower_text for kw in independence_keywords):
            return "Answer this question about independence:\n"
        elif any(kw in lower_text for kw in capital_keywords):
            return "Answer this question about capital city:\n"
        else:
            return ""  # No prefix needed

class ConversationManager:
    """High-level manager for conversation flow"""

    def __init__(self):
        self.memory = ChatMemory()
        self.conversation_id = 0

    def start_conversation(self) -> str:
        """Start a new conversation"""
        self.conversation_id += 1
        self.memory.clear()
        return config.WELCOME_MESSAGE

    def process_user_input(self, user_input: str) -> str:
        """
        Process user input and generate bot response

        Args:
            user_input: The user's message

        Returns:
            Bot's response
        """
        if not user_input.strip():
            return "Please enter a message."

        # Check for exit commands
        if user_input.lower().strip() in config.EXIT_COMMANDS:
            return "EXIT"

        # Add user message to memory
        self.memory.add_user_message(user_input)

        # Get conversation context
        context = self.memory.get_conversation_context()
        intent_prefix = self.memory.get_intent_prefix(user_input)
        

        if context:
            prompt = f"{context}\n{intent_prefix}User: {user_input}\nAssistant:"
        else:
            prompt = f"{intent_prefix}User: {user_input}\nAssistant:"

       

        # Generate response
        bot_response = model_loader.generate_response(prompt)

        # Add bot response to memory
        if bot_response and not bot_response.startswith("Error"):
            self.memory.add_bot_message(bot_response)

        return bot_response

    def get_conversation_summary(self) -> str:
        """Get a summary of the current conversation"""
        stats = self.memory.get_stats()
        return f"Conversation {self.conversation_id}: {stats['current_messages']} messages in memory"

# Global conversation manager instance
conversation_manager = ConversationManager()
