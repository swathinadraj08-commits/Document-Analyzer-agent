"""Session-based document memory store."""

import uuid
from datetime import datetime
from typing import Dict, List, Any


class MemoryStore:
    """In-memory document storage for sessions."""
    
    def __init__(self):
        self.document_store = {}
    
    def create_session(self, file_name: str, raw_text: str, chunks: List[str]) -> str:
        """
        Create a new document session.
        
        Args:
            file_name: Original file name
            raw_text: Raw extracted text
            chunks: Text chunks for processing
        
        Returns:
            Session ID
        """
        session_id = str(uuid.uuid4())
        
        self.document_store[session_id] = {
            "file_name": file_name,
            "text": raw_text,
            "chunks": chunks,
            "summaries": {
                "low": None,
                "medium": None,
                "high": None
            },
            "insights": None,
            "created_at": datetime.now().isoformat(),
            "chat_history": []
        }
        
        return session_id
    
    def get_session(self, session_id: str) -> Dict[str, Any]:
        """
        Get session data.
        
        Args:
            session_id: Session ID
        
        Returns:
            Session data or None
        """
        return self.document_store.get(session_id)
    
    def session_exists(self, session_id: str) -> bool:
        """Check if session exists."""
        return session_id in self.document_store
    
    def delete_session(self, session_id: str) -> bool:
        """Delete a session."""
        if session_id in self.document_store:
            del self.document_store[session_id]
            return True
        return False
    
    def update_summary(self, session_id: str, level: str, summary: str) -> bool:
        """
        Update summary for a level.
        
        Args:
            session_id: Session ID
            level: Summary level (low, medium, high)
            summary: Summary text
        
        Returns:
            Success status
        """
        if session_id not in self.document_store:
            return False
        
        if level not in ["low", "medium", "high"]:
            return False
        
        self.document_store[session_id]["summaries"][level] = summary
        return True
    
    def get_summary(self, session_id: str, level: str) -> str:
        """Get summary for a level."""
        if session_id not in self.document_store:
            return None
        
        return self.document_store[session_id]["summaries"].get(level)
    
    def update_insights(self, session_id: str, insights: str) -> bool:
        """Update insights."""
        if session_id not in self.document_store:
            return False
        
        self.document_store[session_id]["insights"] = insights
        return True
    
    def get_insights(self, session_id: str) -> str:
        """Get insights."""
        if session_id not in self.document_store:
            return None
        
        return self.document_store[session_id]["insights"]
    
    def add_chat_message(self, session_id: str, role: str, content: str) -> bool:
        """
        Add message to chat history.
        
        Args:
            session_id: Session ID
            role: Message role (user, assistant)
            content: Message content
        
        Returns:
            Success status
        """
        if session_id not in self.document_store:
            return False
        
        self.document_store[session_id]["chat_history"].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        return True
    
    def get_chat_history(self, session_id: str) -> List[Dict[str, str]]:
        """Get chat history."""
        if session_id not in self.document_store:
            return []
        
        return self.document_store[session_id]["chat_history"]
    
    def get_document_text(self, session_id: str) -> str:
        """Get full document text."""
        if session_id not in self.document_store:
            return None
        
        return self.document_store[session_id]["text"]
    
    def get_document_chunks(self, session_id: str) -> List[str]:
        """Get document chunks."""
        if session_id not in self.document_store:
            return []
        
        return self.document_store[session_id]["chunks"]
    
    def get_all_sessions(self) -> List[str]:
        """Get list of all active sessions."""
        return list(self.document_store.keys())
    
    def clear_all(self) -> None:
        """Clear all sessions."""
        self.document_store.clear()


# Global memory store instance
memory_store = MemoryStore()
