from transformers import pipeline
import torch

try:
    print("Loading transformer pipeline...")
    generator = pipeline('text-generation', model='distilgpt2', device=-1) # Force CPU
    print("Generating response...")
    res = generator("Hello, how are you?", max_length=50, num_return_sequences=1)
    print("Response:", res[0]['generated_text'])
    print("Transformer works!")
except Exception as e:
    print(f"Error: {e}")
