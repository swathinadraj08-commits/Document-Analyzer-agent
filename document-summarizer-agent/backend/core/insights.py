"""Insight extraction module for documents."""

from typing import List
from core.openrouter_client import openrouter_client


class InsightExtractor:
    """Extract structured insights from documents."""
    
    def __init__(self):
        self.client = openrouter_client
    
    def extract_insights(self, text: str, chunks: List[str] = None) -> str:
        """
        Extract comprehensive insights from document.
        
        Extracts:
        1. Key topics
        2. Critical findings
        3. Risks / concerns
        4. Actionable recommendations
        5. Final conclusions
        
        Args:
            text: Full document text
            chunks: Optional document chunks for context
        
        Returns:
            Structured insights as formatted text
        """
        system_prompt = (
            "You are a document analysis expert. "
            "Extract structured insights from documents based strictly on their content. "
            "Do not add external knowledge. "
            "Present information clearly in bullet format."
        )
        
        user_prompt = (
            "Extract insights from the following document in these categories:\n\n"
            "1. KEY TOPICS\n"
            "   - Main subjects and themes covered\n\n"
            "2. CRITICAL FINDINGS\n"
            "   - Important discoveries and conclusions\n\n"
            "3. RISKS / CONCERNS\n"
            "   - Potential issues or problems mentioned\n\n"
            "4. ACTIONABLE RECOMMENDATIONS\n"
            "   - Specific actions suggested or implied\n\n"
            "5. FINAL CONCLUSIONS\n"
            "   - Overall takeaways and summary points\n\n"
            "Use bullet format for clarity. Base everything on the document.\n\n"
            f"DOCUMENT:\n{text}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=1500
        )
    
    def extract_key_topics(self, text: str) -> str:
        """Extract main topics from document."""
        system_prompt = "You are a document analysis expert."
        
        user_prompt = (
            "Identify and list the key topics covered in this document. "
            "Use bullet points. Base on document content only.\n\n"
            f"DOCUMENT:\n{text[:3000]}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=400
        )
    
    def extract_findings(self, text: str) -> str:
        """Extract critical findings from document."""
        system_prompt = "You are a document analysis expert."
        
        user_prompt = (
            "List the critical findings and important conclusions from this document. "
            "Use bullet points. Base on document content only.\n\n"
            f"DOCUMENT:\n{text[:3000]}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=500
        )
    
    def extract_risks(self, text: str) -> str:
        """Extract risks and concerns from document."""
        system_prompt = "You are a document analysis expert."
        
        user_prompt = (
            "Identify any risks, concerns, or issues mentioned or implied in this document. "
            "Use bullet points. Base on document content only.\n\n"
            f"DOCUMENT:\n{text[:3000]}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=400
        )
    
    def extract_recommendations(self, text: str) -> str:
        """Extract actionable recommendations from document."""
        system_prompt = "You are a document analysis expert."
        
        user_prompt = (
            "List actionable recommendations and suggested actions from this document. "
            "Use bullet points. Base on document content only.\n\n"
            f"DOCUMENT:\n{text[:3000]}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.3,
            max_tokens=400
        )


# Global insight extractor instance
insight_extractor = InsightExtractor()
