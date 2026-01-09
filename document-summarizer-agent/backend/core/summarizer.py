"""Document summarization module with 3-level summarization."""

from typing import List
from core.openrouter_client import openrouter_client


class Summarizer:
    """3-level document summarizer."""
    
    def __init__(self):
        self.client = openrouter_client
    
    def summarize_low(self, text: str, chunks: List[str] = None) -> str:
        """
        Generate low-level summary (quick overview).
        
        Provides 5-6 bullet points covering main idea.
        
        Args:
            text: Full document text
            chunks: Optional document chunks for context
        
        Returns:
            Low-level summary
        """
        system_prompt = (
            "You are a document analysis expert. "
            "Provide concise, accurate summaries based strictly on document content."
        )
        
        user_prompt = (
            "Summarize the following document in 5-6 bullet points. "
            "Focus only on the main idea. Be concise and clear.\n\n"
            f"DOCUMENT:\n{text[:3000]}"  # Use first 3000 chars
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=500
        )
    
    def summarize_medium(self, text: str, chunks: List[str] = None) -> str:
        """
        Generate medium-level summary (structured).
        
        Provides structured summary with:
        - Introduction
        - Key sections
        - Important observations
        - Final conclusion
        
        Args:
            text: Full document text
            chunks: Optional document chunks for context
        
        Returns:
            Medium-level summary
        """
        system_prompt = (
            "You are a document analysis expert. "
            "Provide well-structured, accurate summaries based strictly on document content."
        )
        
        user_prompt = (
            "Create a structured summary of the following document with these sections:\n"
            "1. Introduction - Main topic and context\n"
            "2. Key Sections - Important parts and their details\n"
            "3. Important Observations - Key findings and insights\n"
            "4. Final Conclusion - Summary and main takeaways\n\n"
            f"DOCUMENT:\n{text[:4000]}"  # Use first 4000 chars
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=1000
        )
    
    def summarize_high(self, text: str, chunks: List[str] = None) -> str:
        """
        Generate high-level summary (deep understanding).
        
        Provides detailed explanation preserving technical meaning.
        
        Args:
            text: Full document text
            chunks: Optional document chunks for context
        
        Returns:
            High-level summary
        """
        system_prompt = (
            "You are an expert document analyst. "
            "Provide comprehensive, detailed summaries that preserve technical accuracy. "
            "Base all analysis strictly on the document content. "
            "Do not add external knowledge or assumptions."
        )
        
        user_prompt = (
            "Provide a detailed, comprehensive summary of the following document. "
            "Explain concepts clearly while preserving technical meaning. "
            "Cover all important aspects, context, and details.\n\n"
            f"DOCUMENT:\n{text}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=2000
        )
    
    def summarize_all_levels(self, text: str, chunks: List[str] = None) -> dict:
        """
        Generate summaries for all 3 levels.
        
        Args:
            text: Full document text
            chunks: Optional document chunks for context
        
        Returns:
            Dictionary with low, medium, high summaries
        """
        return {
            "low": self.summarize_low(text, chunks),
            "medium": self.summarize_medium(text, chunks),
            "high": self.summarize_high(text, chunks)
        }


# Global summarizer instance
summarizer = Summarizer()
