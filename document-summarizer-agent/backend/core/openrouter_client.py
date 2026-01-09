"""OpenRouter API client for LLM interactions."""

import requests
import json
import time
from typing import Optional
from datetime import datetime
from config import OPENROUTER_API_KEY, OPENROUTER_MODEL, OPENROUTER_URL


class OpenRouterClient:
    """Client for interacting with OpenRouter API."""
    
    def __init__(self, api_key: str = OPENROUTER_API_KEY, model: str = OPENROUTER_MODEL):
        """
        Initialize OpenRouter client.
        
        Args:
            api_key: OpenRouter API key
            model: Model to use
        """
        self.api_key = api_key
        self.model = model
        self.base_url = OPENROUTER_URL
        # Rate limiting: free tier allows ~1 request per 60 seconds
        self.last_request_time = None
        self.min_interval_seconds = 65  # Wait 65 seconds between free tier requests
    
    def _get_headers(self) -> dict:
        """Get request headers."""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "Document Summarizer Agent",
            "Content-Type": "application/json"
        }
    
    def call_llm(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 2000,
        max_retries: int = 3
    ) -> str:
        """
        Call LLM with system and user prompts, with retry logic for rate limits.
        Enforces minimum interval between requests for free tier compatibility.
        
        Args:
            system_prompt: System message content
            user_prompt: User message content
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            max_retries: Maximum number of retry attempts
        
        Returns:
            LLM response text
        
        Raises:
            Exception: If API call fails after retries
        """
        # ENFORCE RATE LIMIT: Wait if needed before making request
        if self.last_request_time is not None:
            elapsed = time.time() - self.last_request_time
            if elapsed < self.min_interval_seconds:
                wait_time = self.min_interval_seconds - elapsed
                print(f"[Rate Limit Protection] Free tier requires {self.min_interval_seconds}s between requests.")
                print(f"[Rate Limit Protection] Waiting {wait_time:.1f}s before next request...")
                time.sleep(wait_time)
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        for attempt in range(max_retries):
            try:
                # Record request time BEFORE making the request
                self.last_request_time = time.time()
                
                response = requests.post(
                    self.base_url,
                    headers=self._get_headers(),
                    json=payload,
                    timeout=60
                )
                
                # Handle rate limiting with exponential backoff (don't raise yet)
                if response.status_code == 429:
                    wait_time = 2 ** attempt  # 1s, 2s, 4s
                    if attempt < max_retries - 1:
                        print(f"Rate limited (429). Waiting {wait_time}s before retry {attempt + 1}/{max_retries}...")
                        time.sleep(wait_time)
                        continue  # Try again
                    else:
                        raise Exception(f"OpenRouter API rate limit exceeded. The free tier has request limits. Please wait a few minutes and try again, or upgrade your API plan for higher limits.")
                
                # For other HTTP errors
                if response.status_code >= 400:
                    try:
                        error_detail = response.json().get('error', response.text)
                    except:
                        error_detail = response.text
                    raise Exception(f"API Error ({response.status_code}): {error_detail}")
                
                result = response.json()
                
                if "error" in result:
                    raise Exception(f"API Error: {result['error']}")
                
                return result["choices"][0]["message"]["content"]
            
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    print(f"Request timeout. Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                    continue
                else:
                    raise Exception("API request timeout after multiple attempts")
            except Exception as e:
                # If it's a rate limit or we've exhausted retries, re-raise
                if "Rate limited" in str(e) or attempt == max_retries - 1:
                    raise
                # Otherwise retry
                wait_time = 2 ** attempt
                print(f"Error occurred: {str(e)[:100]}. Retrying in {wait_time}s...")
                time.sleep(wait_time)
                continue
        
        raise Exception("Failed to call LLM after all retries")
    
    def call_llm_simple(self, prompt: str, temperature: float = 0.3, max_tokens: int = 2000) -> str:
        """
        Call LLM with a single prompt (no system message).
        
        Args:
            prompt: User prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
        
        Returns:
            LLM response text
        """
        return self.call_llm(
            system_prompt="You are a helpful assistant.",
            user_prompt=prompt,
            temperature=temperature,
            max_tokens=max_tokens
        )


# Global client instance
openrouter_client = OpenRouterClient()
