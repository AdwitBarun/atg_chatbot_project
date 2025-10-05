"""
Demo Examples for ATG Chatbot Testing
Contains sample interactions and test cases
"""

import sys
import time
from model_loader import model_loader
from chat_memory import conversation_manager
import config

class ChatbotDemo:
    """Demonstrates chatbot capabilities with predefined examples"""

    def __init__(self):
        self.examples = [
            {
                "title": "General Knowledge",
                "conversations": [
                    ("What is the capital of France?", "Expected: Paris"),
                    ("And what about Italy?", "Expected: Rome"),
                    ("Tell me about both countries.", "Expected: Information about France and Italy")
                ]
            },
            {
                "title": "Conversational Context",
                "conversations": [
                    ("My name is Alex.", "Expected: Acknowledgment"),
                    ("What's my name?", "Expected: Alex"),
                    ("How old are you?", "Expected: AI response about being an AI"),
                    ("Do you remember my name?", "Expected: Yes, Alex")
                ]
            },
            {
                "title": "Problem Solving",
                "conversations": [
                    ("What is 15 + 27?", "Expected: 42"),
                    ("Can you help me with Python?", "Expected: Offer to help"),
                    ("How do I create a list?", "Expected: Python list syntax")
                ]
            }
        ]

    def run_demo(self):
        """Run all demo scenarios"""
        print("🤖 ATG Chatbot Demo Mode")
        print("="*50)

        # Initialize model
        print("Loading model...")
        if not model_loader.load_model():
            print("Failed to load model for demo")
            return False

        print("✅ Model loaded successfully\n")

        for i, example in enumerate(self.examples, 1):
            print(f"Demo {i}: {example['title']}")
            print("-" * 30)

            # Start fresh conversation
            conversation_manager.start_conversation()

            for user_msg, expected in example['conversations']:
                print(f"User: {user_msg}")

                # Generate response
                response = conversation_manager.process_user_input(user_msg)

                print(f"Bot: {response}")
                print(f"Note: {expected}")
                print()

                # Small delay for readability
                time.sleep(1)

            print("=" * 50)
            print()

    def interactive_test(self):
        """Interactive testing mode"""
        print("🧪 Interactive Test Mode")
        print("Type messages to test the chatbot")
        print("Type 'quit' to exit test mode\n")

        if not model_loader.load_model():
            print("Failed to load model")
            return

        conversation_manager.start_conversation()

        while True:
            try:
                user_input = input("Test> ").strip()
                if user_input.lower() in ['quit', 'exit']:
                    break

                if not user_input:
                    continue

                response = conversation_manager.process_user_input(user_input)
                print(f"Bot> {response}\n")

            except KeyboardInterrupt:
                print("\nTest mode ended")
                break

def run_benchmark():
    """Simple performance benchmark"""
    print("🏃 Running Performance Benchmark")
    print("-" * 30)

    if not model_loader.load_model():
        print("Failed to load model")
        return

    test_messages = [
        "Hello, how are you?",
        "What is artificial intelligence?",
        "Tell me a joke.",
        "What is the weather like?",
        "Goodbye!"
    ]

    conversation_manager.start_conversation()
    total_time = 0

    for i, msg in enumerate(test_messages, 1):
        print(f"Test {i}/5: {msg}")

        start_time = time.time()
        response = conversation_manager.process_user_input(msg)
        end_time = time.time()

        response_time = end_time - start_time
        total_time += response_time

        print(f"Response: {response[:50]}...")
        print(f"Time: {response_time:.2f}s\n")

    avg_time = total_time / len(test_messages)
    print(f"Average response time: {avg_time:.2f}s")
    print(f"Total benchmark time: {total_time:.2f}s")

def main():
    """Main demo function"""
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()

        demo = ChatbotDemo()

        if mode == "demo":
            demo.run_demo()
        elif mode == "test":
            demo.interactive_test()
        elif mode == "benchmark":
            run_benchmark()
        else:
            print("Usage: python demo_examples.py [demo|test|benchmark]")
    else:
        print("ATG Chatbot Demo Examples")
        print("Usage:")
        print("  python demo_examples.py demo       # Run predefined demos")
        print("  python demo_examples.py test       # Interactive testing")
        print("  python demo_examples.py benchmark  # Performance benchmark")

if __name__ == "__main__":
    main()
