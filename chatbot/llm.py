"""
LLM Interface for KoboldCpp with Qwen2.5 (OpenAI-compatible API)
"""
import requests
import json
from config import Config

class LLMClient:
    def __init__(self):
        self.api_url = Config.LLM_API_URL
        self.model = Config.LLM_MODEL
        self.max_tokens = Config.LLM_MAX_TOKENS
        self.temperature = Config.LLM_TEMPERATURE
    
    def generate(self, prompt, system_prompt=None):
        """
        Generate response from LLM using OpenAI-compatible API
        Args:
            prompt: User message
            system_prompt: Optional system prompt
        Returns:
            str: Generated response
        """
        messages = []
        
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature
        }
        
        try:
            response = requests.post(
                self.api_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=120
            )
            response.raise_for_status()
            
            result = response.json()
            return result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
        
        except requests.exceptions.RequestException as e:
            print(f"Error calling LLM API: {e}")
            return "I apologize, but I'm having trouble connecting to the AI service. Please try again later."

# Global LLM client instance
llm_client = LLMClient()
