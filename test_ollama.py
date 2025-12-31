#!/usr/bin/env python3
"""Quick verification of Ollama functionality"""

import os
import json

os.environ['OLLAMA_MODEL'] = 'llama3.2'

from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama-not-needed",
)

print("Testing Ollama + Llama 3.2...")
print("=" * 60)

try:
    response = client.chat.completions.create(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        messages=[
            {"role": "system", "content": "You are an AI assistant"},
            {"role": "user", "content": "Please briefly introduce convolutional neural networks"}
        ],
        max_tokens=500,
        temperature=0.7,
    )
    
    result = response.choices[0].message.content
    print(result)
    print("=" * 60)
    print("✅ Ollama is working properly!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
