"""
Model and Tokenizer Loader for ATG Chatbot
Implements lazy loading and error handling for HuggingFace models
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from typing import Optional, Tuple
import config

class ModelLoader:
    """Handles loading and management of the language model and tokenizer"""

    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.generator = None
        self.device = self._get_device()

    def _get_device(self) -> str:
        """Determine the best available device"""
        if config.DEVICE == "auto":
            if torch.cuda.is_available():
                return "cuda"
            elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
                return "mps"  # Apple Silicon
            else:
                return "cpu"
        return config.DEVICE

    def load_model(self) -> bool:
        """
        Load the model and tokenizer with fallback strategy
        Returns True if successful, False otherwise
        """
        if self.model is not None:
            return True

        models_to_try = [config.MODEL_NAME, config.FALLBACK_MODEL]

        for model_name in models_to_try:
            try:
                print(f"Loading model: {model_name}")
                print(f"Using device: {self.device}")

                # Load tokenizer first (lighter operation)
                self.tokenizer = AutoTokenizer.from_pretrained(
                    model_name,
                    trust_remote_code=True,
                    padding_side="left"  # Better for generation
                )

                # Set pad token if not present
                if self.tokenizer.pad_token is None:
                    self.tokenizer.pad_token = self.tokenizer.eos_token

                # Load model with optimizations
                self.model = AutoModelForCausalLM.from_pretrained(
                    model_name,
                    torch_dtype=torch.float16 if self.device != "cpu" else torch.float32,
                    device_map="auto" if self.device != "cpu" else None,
                    trust_remote_code=True,
                    low_cpu_mem_usage=config.LOW_CPU_MEM_USAGE
                )

                # Move to device if needed
                if self.device == "cpu":
                    self.model = self.model.to(self.device)

                # Create generation pipeline
                self.generator = pipeline(
                    "text-generation",
                    model=self.model,
                    tokenizer=self.tokenizer,
                    device=0 if self.device == "cuda" else -1,
                    torch_dtype=torch.float16 if self.device != "cpu" else torch.float32
                )

                print(f"✅ Successfully loaded {model_name}")
                return True

            except Exception as e:
                print(f"❌ Failed to load {model_name}: {e}")
                continue

        print("❌ Failed to load any model")
        return False

    def generate_response(self, input_text: str) -> str:
        """
        Generate response using the loaded model

        Args:
            input_text: The formatted conversation context

        Returns:
            Generated response text
        """
        if self.generator is None:
            return "Error: Model not loaded"

        try:
            # Generate with configured parameters
            outputs = self.generator(
                input_text,
                max_new_tokens=config.MAX_NEW_TOKENS,
                temperature=config.TEMPERATURE,
                top_p=config.TOP_P,
                do_sample=config.DO_SAMPLE,
                pad_token_id=self.tokenizer.pad_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
                use_cache=config.USE_CACHE,
                return_full_text=False  # Only return new tokens
            )

            # Extract generated text
            response = outputs[0]['generated_text'].strip()

            # Clean up response
            response = self._clean_response(response)

            return response

        except Exception as e:
            return f"Error generating response: {e}"

    def _clean_response(self, response: str) -> str:
        """Clean and format the generated response"""
        # Remove common artifacts
        response = response.replace("<|endoftext|>", "")
        response = response.replace("<|im_end|>", "")
        response = response.replace("<eos>", "")

        # Split by lines and take the first meaningful line
        lines = [line.strip() for line in response.split('\n') if line.strip()]
        if lines:
            response = lines[0]

        # Limit response length to prevent excessive output
        if len(response) > 300:
            response = response[:300].rsplit(' ', 1)[0] + "..."

        return response

    def count_tokens(self, text: str) -> int:
        """Count the number of tokens in text"""
        if self.tokenizer is None:
            return len(text.split())  # Rough approximation
        return len(self.tokenizer.encode(text))

    def is_loaded(self) -> bool:
        """Check if model and tokenizer are loaded"""
        return self.model is not None and self.tokenizer is not None

# Global model loader instance
model_loader = ModelLoader()
