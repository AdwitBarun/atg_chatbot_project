#!/usr/bin/env python3
"""
ATG Technical Assignment: Local Command-Line Chatbot Interface
Main entry point for the chatbot application
"""

import sys
import argparse
import time
from pathlib import Path

# Import our custom modules
import config
from model_loader import model_loader
from chat_memory import conversation_manager

class ChatbotCLI:
    """Command Line Interface for the chatbot"""

    def __init__(self):
        self.running = False
        self.model_loaded = False

    def setup_argparse(self) -> argparse.ArgumentParser:
        """Setup command line argument parsing"""
        parser = argparse.ArgumentParser(
            description="ATG Local Chatbot - A minimalist conversational AI",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  python interface.py                    # Start interactive chat
  python interface.py --model cpu        # Force CPU usage
  python interface.py --window-size 3    # Use 3-turn memory window
  python interface.py --temperature 0.5  # Lower creativity
            """
        )

        parser.add_argument(
            "--model",
            choices=["auto", "cpu", "cuda"],
            default=config.DEVICE,
            help="Device to run the model on (default: auto)"
        )

        parser.add_argument(
            "--window-size",
            type=int,
            default=config.WINDOW_SIZE,
            help=f"Number of conversation turns to remember (default: {config.WINDOW_SIZE})"
        )

        parser.add_argument(
            "--temperature",
            type=float,
            default=config.TEMPERATURE,
            help=f"Response creativity (0.1-1.0, default: {config.TEMPERATURE})"
        )

        parser.add_argument(
            "--max-tokens",
            type=int,
            default=config.MAX_NEW_TOKENS,
            help=f"Maximum response length (default: {config.MAX_NEW_TOKENS})"
        )

        parser.add_argument(
            "--version",
            action="version",
            version="ATG Chatbot v1.0"
        )

        return parser

    def apply_cli_config(self, args: argparse.Namespace) -> None:
        """Apply command line arguments to configuration"""
        config.DEVICE = args.model
        config.WINDOW_SIZE = args.window_size
        config.TEMPERATURE = max(0.1, min(1.0, args.temperature))
        config.MAX_NEW_TOKENS = max(10, min(500, args.max_tokens))

        # Update conversation manager with new window size
        conversation_manager.memory.window_size = config.WINDOW_SIZE
        conversation_manager.memory.messages = conversation_manager.memory.messages.__class__(
            maxlen=config.WINDOW_SIZE * 2
        )

    def initialize_model(self) -> bool:
        """Initialize the language model"""
        print("🔄 Initializing chatbot...")
        print("This may take a moment on first run (downloading model)...")

        start_time = time.time()
        success = model_loader.load_model()
        load_time = time.time() - start_time

        if success:
            print(f"✅ Model loaded successfully in {load_time:.2f}s")
            self.model_loaded = True
            return True
        else:
            print("❌ Failed to load model. Please check your internet connection and try again.")
            return False

    def display_welcome(self) -> None:
        """Display welcome message and instructions"""
        print("\n" + "="*60)
        print("🤖 ATG Technical Assignment - Local Chatbot")
        print("="*60)
        print(f"Model: {config.MODEL_NAME}")
        print(f"Device: {model_loader.device}")
        print(f"Memory: {config.WINDOW_SIZE} turn sliding window")
        print(f"Temperature: {config.TEMPERATURE}")
        print("\nType your messages and press Enter to chat.")
        print("Commands: /exit, /quit to exit")
        print("="*60)
        print()

    def format_bot_response(self, response: str) -> str:
        """Format the bot's response for display"""
        if response == "EXIT":
            return config.GOODBYE_MESSAGE
        elif response.startswith("Error"):
            return f"🔥 {response}"
        else:
            return f"{config.BOT_SYMBOL}{response}"

    def get_user_input(self) -> str:
        """Get user input with proper handling"""
        try:
            user_input = input(config.PROMPT_SYMBOL).strip()
            return user_input
        except KeyboardInterrupt:
            print("\n" + config.GOODBYE_MESSAGE)
            return "/exit"
        except EOFError:
            return "/exit"

    def run_interactive_loop(self) -> None:
        """Main interactive chat loop"""
        self.running = True

        while self.running:
            try:
                # Get user input
                user_input = self.get_user_input()

                if not user_input:
                    continue

                # Process input and get response
                response = conversation_manager.process_user_input(user_input)

                # Handle exit
                if response == "EXIT":
                    print(config.GOODBYE_MESSAGE)
                    break

                # Display response
                print(self.format_bot_response(response))
                print()  # Empty line for readability

            except KeyboardInterrupt:
                print("\n" + config.GOODBYE_MESSAGE)
                break
            except Exception as e:
                print(f"🔥 Unexpected error: {e}")
                print("Type /exit to quit or continue chatting...")

    def run(self, args: argparse.Namespace) -> int:
        """Main execution method"""
        # Apply configuration
        self.apply_cli_config(args)

        # Initialize model
        if not self.initialize_model():
            return 1

        # Display welcome
        self.display_welcome()

        # Start conversation
        conversation_manager.start_conversation()

        # Run interactive loop
        self.run_interactive_loop()

        return 0

def main():
    """Entry point for the application"""
    # Create CLI instance
    cli = ChatbotCLI()

    # Parse arguments
    parser = cli.setup_argparse()
    args = parser.parse_args()

    # Run the application
    try:
        exit_code = cli.run(args)
        sys.exit(exit_code)
    except Exception as e:
        print(f"🔥 Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
