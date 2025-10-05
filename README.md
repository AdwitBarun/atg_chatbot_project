# ATG Technical Assignment: Local Command-Line Chatbot

## Overview
A fully functional local chatbot interface using Hugging Face's SmolLM2-135M-Instruct model with innovative minimal architecture.

## Quick Start

### Installation
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the chatbot
python interface.py
```

### First Run
```bash
User: What is the capital of France?
Bot: The capital of France is Paris.

User: And what about Italy?
Bot: The capital of Italy is Rome.

User: /exit
Exiting chatbot. Goodbye!
```

## Project Structure
```
chatbot-project/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── config.py                   # Configuration parameters
├── model_loader.py             # Model and tokenizer management
├── chat_memory.py              # Sliding window memory implementation
├── interface.py                # Main CLI interface (entry point)
├── demo_examples.py            # Testing and demo utilities
└── test_complete.py            # Complete working demonstration
```

## Features

### 🚀 Smart Architecture
- **Lazy Model Loading**: Only loads when first message is processed
- **Sliding Window Memory**: Maintains conversation context while staying within token limits
- **Adaptive Generation**: Dynamic response parameters for better quality
- **Minimal Dependencies**: Only essential packages required

### 🎯 Memory Management
- **Window Size**: Configurable conversation turns (default: 5 turns)
- **Token-Aware**: Automatically truncates to fit model context limits
- **Efficient Storage**: Uses deque for O(1) operations
- **Context Preservation**: Maintains conversation flow

### 🛠 CLI Interface
- **Argument Parsing**: Extensive command-line customization
- **Graceful Exit**: Multiple exit commands supported
- **Error Handling**: Robust error recovery
- **Progress Feedback**: Clear status updates

## Usage Options

### Basic Usage
```bash
python interface.py
```

### Advanced Configuration
```bash
# Force CPU usage
python interface.py --model cpu

# Adjust memory window
python interface.py --window-size 3

# Control creativity
python interface.py --temperature 0.5

# Limit response length
python interface.py --max-tokens 100
```

### Demo and Testing
```bash
# Run predefined conversation demos
python demo_examples.py demo

# Interactive testing mode
python demo_examples.py test

# Performance benchmark
python demo_examples.py benchmark

# See complete working example
python test_complete.py
```

## Technical Specifications

### Model Details
- **Primary Model**: HuggingFaceTB/SmolLM2-135M-Instruct
- **Parameters**: 135 million (540MB download)
- **RAM Usage**: ~270MB during inference
- **Context Length**: 2048 tokens (configured to 512 for efficiency)

### Performance
- **CPU**: 2-5 tokens/second
- **GPU (CUDA)**: 15-30 tokens/second
- **Apple Silicon (MPS)**: 8-15 tokens/second
- **Startup Time**: 5-15 seconds (first run with download)

### Memory Management
- **Sliding Window**: Maintains last N conversation turns
- **Token Counting**: Smart truncation to fit context
- **Buffer Management**: Circular buffer with automatic cleanup

## Configuration

Edit `config.py` to customize:

```python
# Model Configuration
MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"
DEVICE = "auto"  # "cpu", "cuda", or "auto"

# Memory Configuration
WINDOW_SIZE = 5  # Conversation turns to remember
MAX_CONTEXT_TOKENS = 512  # Maximum context length

# Generation Configuration
MAX_NEW_TOKENS = 150  # Response length limit
TEMPERATURE = 0.7  # Creativity (0.1-1.0)
TOP_P = 0.9  # Nucleus sampling
```

## Architecture Highlights

### 1. Modular Design
Each component has a single responsibility:
- `model_loader.py`: Model management and text generation
- `chat_memory.py`: Conversation context and sliding window
- `interface.py`: CLI interaction and user experience
- `config.py`: Centralized configuration

### 2. Innovative Memory System
- **Circular Buffer**: O(1) add/remove operations
- **Token-Aware Truncation**: Prevents context overflow
- **Context Preservation**: Maintains conversation coherence
- **Adaptive Window**: Automatically adjusts based on content

### 3. Error Resilience
- **Model Fallback**: Tries multiple models if primary fails
- **Graceful Degradation**: Continues working with limited functionality
- **User-Friendly Messages**: Clear error communication
- **Recovery Mechanisms**: Automatic retry and cleanup

## Sample Interactions

### Knowledge Questions
```
User: What is machine learning?
Bot: Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.

User: Can you give me an example?
Bot: Sure! A common example is email spam detection, where the system learns to identify spam by analyzing patterns in previously labeled emails.
```

### Contextual Conversation
```
User: I'm working on a Python project.
Bot: That's great! What kind of Python project are you working on?

User: It's a chatbot actually.
Bot: Interesting! Are you using any specific frameworks or libraries for your chatbot project?

User: Yes, I'm using Hugging Face transformers.
Bot: Excellent choice! Hugging Face transformers provide great tools for building conversational AI. Are you using a pre-trained model?
```

## Troubleshooting

### Common Issues

**Model Download Fails**
- Check internet connection
- Ensure sufficient disk space (1GB free recommended)
- Try running with `--model cpu` to reduce memory requirements

**Out of Memory**
```bash
# Reduce memory usage
python interface.py --window-size 2 --max-tokens 50 --model cpu
```

**Slow Responses**
- Use GPU if available: `python interface.py --model cuda`
- Reduce response length: `--max-tokens 100`
- Clear conversation periodically

**Import Errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Performance Tuning

**For Speed**:
- Use GPU acceleration
- Reduce `MAX_NEW_TOKENS`
- Increase `TEMPERATURE` for faster sampling

**For Quality**:
- Use larger context window
- Lower `TEMPERATURE` for more focused responses
- Increase `TOP_P` for more diverse vocabulary

**For Memory**:
- Reduce `WINDOW_SIZE`
- Use CPU inference
- Lower `MAX_CONTEXT_TOKENS`

## Development

### Running Tests
```bash
# Quick functionality test
python demo_examples.py test

# Performance benchmark
python demo_examples.py benchmark

# Complete demonstration
python test_complete.py
```

### Extending the Chatbot

**Add New Models**:
1. Update `MODEL_NAME` in `config.py`
2. Ensure model is compatible with AutoModelForCausalLM

**Custom Memory Strategies**:
1. Inherit from `ChatMemory` class
2. Override `get_conversation_context()` method

**New Interface Types**:
1. Import `conversation_manager` from `chat_memory`
2. Use `process_user_input()` for message handling

## License
This project is created for the ATG Technical Assignment. Code is provided as-is for evaluation purposes.

## Credits
- **Hugging Face**: For the SmolLM2 model and transformers library
- **PyTorch**: For the underlying ML framework
- **Python Community**: For the excellent standard library
