"""
Configuration parameters for the ATG Chatbot
Author: ATG Technical Assignment
"""

# Model Configuration
MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"
FALLBACK_MODEL = "HuggingFaceTB/SmolLM-135M-Instruct"
DEVICE = "auto"  # "cpu", "cuda", or "auto"

# Memory Configuration
WINDOW_SIZE = 5  # Number of conversation turns to remember (user + bot pairs)
MAX_CONTEXT_TOKENS = 512  # Maximum context length to stay within model limits
TOKEN_BUFFER = 50  # Safety buffer for tokenization overhead

# Generation Configuration
MAX_NEW_TOKENS = 150  # Maximum response length
TEMPERATURE = 0.7  # Response creativity (0.1-1.0)
TOP_P = 0.9  # Nucleus sampling parameter
DO_SAMPLE = True  # Enable sampling for more diverse responses
PAD_TOKEN_ID = None  # Will be set automatically

# CLI Configuration
PROMPT_SYMBOL = "User: "
BOT_SYMBOL = "Bot: "
EXIT_COMMANDS = ["/exit", "/quit", "exit", "quit"]
WELCOME_MESSAGE = "🤖 ATG Local Chatbot initialized! Type '/exit' to quit."
GOODBYE_MESSAGE = "Exiting chatbot. Goodbye!"

# Performance Configuration
BATCH_SIZE = 1  # Keep at 1 for interactive chat
USE_CACHE = True  # Enable KV cache for faster generation
LOW_CPU_MEM_USAGE = True  # Optimize for CPU memory usage
