#!/usr/bin/env python3
"""
Simple test to check if we can create embeddings using transformers
"""

from transformers import AutoTokenizer, AutoModel
import torch
import numpy as np

def test_embeddings():
    # Use a lightweight model for embeddings
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

    try:
        # Load tokenizer and model
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModel.from_pretrained(model_name)

        # Test text
        text = "This is a test sentence for embedding."

        # Tokenize the text
        inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)

        # Generate embeddings
        with torch.no_grad():
            outputs = model(**inputs)
            # Use mean pooling to get sentence embedding
            embeddings = outputs.last_hidden_state.mean(dim=1)

        print(f"Embedding shape: {embeddings.shape}")
        print("Embedding generation successful!")
        return embeddings.numpy().tolist()[0]  # Return as list

    except Exception as e:
        print(f"Error generating embeddings: {e}")
        return None

if __name__ == "__main__":
    embedding = test_embeddings()
    if embedding:
        print(f"Sample embedding (first 5 values): {embedding[:5]}")