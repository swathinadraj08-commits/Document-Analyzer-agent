"""Document-grounded Q&A engine."""

from typing import List
from core.openrouter_client import openrouter_client


class QAEngine:
    """Document-grounded question answering."""
    
    def __init__(self):
        self.client = openrouter_client
    
    def find_relevant_chunks(self, question: str, chunks: List[str], top_k: int = 3) -> List[str]:
        """
        Find most relevant chunks for a question.
        
        Simple relevance scoring based on keyword overlap.
        
        Args:
            question: User question
            chunks: Document chunks
            top_k: Number of top chunks to return
        
        Returns:
            List of relevant chunks
        """
        question_words = set(question.lower().split())
        
        # Score chunks based on word overlap
        scored_chunks = []
        for chunk in chunks:
            chunk_words = set(chunk.lower().split())
            overlap = len(question_words & chunk_words)
            scored_chunks.append((overlap, chunk))
        
        # Sort by score and return top k
        scored_chunks.sort(reverse=True, key=lambda x: x[0])
        relevant = [chunk for _, chunk in scored_chunks[:top_k]]
        
        return relevant if relevant else chunks[:top_k]
    
    def answer_question(
        self,
        question: str,
        text: str,
        chunks: List[str] = None
    ) -> str:
        """
        Answer question based on document content only.
        
        Args:
            question: User question
            text: Full document text
            chunks: Optional document chunks for better relevance
        
        Returns:
            Answer based on document content
        """
        system_prompt = (
            "You are a document analysis assistant. "
            "IMPORTANT RULES:\n"
            "1. Answer ONLY using the provided document content\n"
            "2. Do NOT add external knowledge\n"
            "3. Do NOT make assumptions\n"
            "4. If the answer is not in the document, say: "
            "'The answer is not available in the uploaded document.'\n"
            "5. Be accurate and cite relevant parts when possible"
        )
        
        # Use chunks if available to reduce context size
        if chunks:
            relevant_chunks = self.find_relevant_chunks(question, chunks, top_k=5)
            context = "\n---\n".join(relevant_chunks)
        else:
            context = text
        
        user_prompt = (
            f"Based on the document below, answer this question: {question}\n\n"
            "Answer strictly from the document content. If not found, say the answer is not available.\n\n"
            f"DOCUMENT CONTENT:\n{context}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.2,  # Lower temperature for factual answers
            max_tokens=800
        )
    
    def answer_with_context(
        self,
        question: str,
        relevant_chunks: List[str]
    ) -> str:
        """
        Answer question with pre-selected relevant chunks.
        
        Args:
            question: User question
            relevant_chunks: Already selected relevant chunks
        
        Returns:
            Answer based on provided chunks
        """
        system_prompt = (
            "You are a document analysis assistant. "
            "Answer ONLY using the provided document excerpts. "
            "Do NOT add external knowledge. "
            "If the answer is not available, say so clearly."
        )
        
        context = "\n---\n".join(relevant_chunks)
        
        user_prompt = (
            f"Question: {question}\n\n"
            "Answer based on these document excerpts:\n\n"
            f"{context}"
        )
        
        return self.client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.2,
            max_tokens=800
        )
    
    def verify_relevance(self, question: str, text: str) -> bool:
        """
        Check if document likely contains answer to question.
        
        Args:
            question: User question
            text: Document text
        
        Returns:
            True if likely relevant, False otherwise
        """
        question_words = set(question.lower().split())
        text_words = set(text.lower().split())
        
        # If more than 30% of question words appear in text, likely relevant
        overlap = len(question_words & text_words)
        similarity = overlap / len(question_words) if question_words else 0
        
        return similarity > 0.3


# Global QA engine instance
qa_engine = QAEngine()
