"""
LLM Client Module
Supports multiple open-source large language model providers
"""

import os
import json
from abc import ABC, abstractmethod
from typing import Optional, List
import openai
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class LLMClientBase(ABC):
    """LLM client base class"""
    
    @abstractmethod
    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 2000) -> str:
        """Generate response"""
        pass
    
    @abstractmethod
    def chat(self, messages: List[dict], max_tokens: int = 2000) -> str:
        """Chat mode"""
        pass


class OpenAIClient(LLMClientBase):
    """OpenAI API client"""
    
    def __init__(self, api_key: str = None, base_url: str = None, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.model = model
        
        if self.base_url and "openai.com" not in self.base_url:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
        else:
            self.client = OpenAI(api_key=self.api_key)
    
    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 2000) -> str:
        """Generate text"""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        return self.chat(messages, max_tokens)
    
    def chat(self, messages: List[dict], max_tokens: int = 2000) -> str:
        """Chat mode"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI API call failed: {str(e)}")


class OllamaClient(LLMClientBase):
    """Ollama local model client"""
    
    def __init__(self, base_url: str = None, model: str = "llama2"):
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = model
        self.client = OpenAI(
            api_key="ollama-not-needed",
            base_url=f"{self.base_url}/v1"
        )
    
    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 2000) -> str:
        """Generate text"""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        return self.chat(messages, max_tokens)
    
    def chat(self, messages: List[dict], max_tokens: int = 2000) -> str:
        """Chat mode"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Ollama API call failed: {str(e)}")


class LocalAIClient(LLMClientBase):
    """LocalAI client"""
    
    def __init__(self, base_url: str = None, model: str = "llama2-7b"):
        self.base_url = base_url or os.getenv("LOCALAI_BASE_URL", "http://localhost:8080")
        self.model = model
        self.client = OpenAI(
            api_key="localai-not-needed",
            base_url=f"{self.base_url}/v1"
        )
    
    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 2000) -> str:
        """Generate text"""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        return self.chat(messages, max_tokens)
    
    def chat(self, messages: List[dict], max_tokens: int = 2000) -> str:
        """Chat mode"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"LocalAI API call failed: {str(e)}")


class LLMClient:
    """LLM client factory"""
    
    _clients = {}
    
    @classmethod
    def get_client(cls, provider: str = None, **kwargs) -> LLMClientBase:
        """Get client for specified provider"""
        provider = provider or os.getenv("LLM_PROVIDER", "openai")
        
        if provider in cls._clients:
            return cls._clients[provider]
        
        if provider == "openai":
            model = kwargs.get('model') or os.getenv("MODEL_NAME", "gpt-3.5-turbo")
            client = OpenAIClient(
                api_key=kwargs.get('api_key'),
                base_url=kwargs.get('base_url'),
                model=model
            )
        elif provider == "ollama":
            model = kwargs.get('model') or os.getenv("OLLAMA_MODEL", "llama3.2")
            client = OllamaClient(
                base_url=kwargs.get('base_url'),
                model=model
            )
        elif provider == "localai":
            model = kwargs.get('model') or os.getenv("LOCALAI_MODEL", "llama2-7b")
            client = LocalAIClient(
                base_url=kwargs.get('base_url'),
                model=model
            )
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")
        
        cls._clients[provider] = client
        return client
    
    @classmethod
    def clear_cache(cls):
        """Clear client cache"""
        cls._clients.clear()
