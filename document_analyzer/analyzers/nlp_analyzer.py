"""
NLP Analyzer for text analysis and information extraction.
"""

from typing import Dict, Any, List
import re


class NLPAnalyzer:
    """Analyzer for Natural Language Processing tasks."""

    def __init__(self):
        """Initialize NLP analyzer."""
        self._setup_patterns()

    def _setup_patterns(self):
        """Set up compiled regex patterns for common entity extraction."""
        self.patterns = {
            'email': re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
            'phone': re.compile(r'\b(?:\+?1[-.]?)?\(?\d{3}\)?[-.]?\d{3}[-.]?\d{4}\b'),
            'date': re.compile(r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? \d{4}\b', re.IGNORECASE),
            'url': re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[\$\-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'),
            'currency': re.compile(r'\$\s?\d+(?:,\d{3})*(?:\.\d{2})?|\d+(?:,\d{3})*(?:\.\d{2})?\s?(?:USD|EUR|GBP)'),
            'percentage': re.compile(r'\d+(?:\.\d+)?%'),
        }

    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract common entities from text using regex patterns.

        Args:
            text: Input text to analyze

        Returns:
            Dictionary with entity types as keys and lists of found entities as values
        """
        entities = {}

        for entity_type, pattern in self.patterns.items():
            matches = pattern.findall(text)
            if matches:
                # Remove duplicates while preserving order
                entities[entity_type] = list(dict.fromkeys(matches))

        return entities

    def extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """
        Extract keywords from text using simple frequency-based approach.

        Args:
            text: Input text to analyze
            top_n: Number of top keywords to return

        Returns:
            List of top keywords
        """
        # Convert to lowercase and split into words
        words = re.findall(r'\b[a-z]{3,}\b', text.lower())

        # Common stop words to filter out
        stop_words = {
            'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can',
            'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him',
            'his', 'how', 'its', 'may', 'new', 'now', 'old', 'see', 'two',
            'who', 'boy', 'did', 'let', 'put', 'say', 'she', 'too', 'use',
            'with', 'this', 'that', 'from', 'they', 'will', 'have', 'there',
            'what', 'which', 'their', 'said', 'each', 'been', 'were', 'when'
        }

        # Filter stop words and count frequency
        word_freq = {}
        for word in words:
            if word not in stop_words:
                word_freq[word] = word_freq.get(word, 0) + 1

        # Sort by frequency and return top N
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in sorted_words[:top_n]]

    def summarize_text(self, text: str, num_sentences: int = 3) -> str:
        """
        Create a simple extractive summary by selecting key sentences.

        Args:
            text: Input text to summarize
            num_sentences: Number of sentences to include in summary

        Returns:
            Summary text
        """
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        if len(sentences) <= num_sentences:
            return text

        # Simple scoring: prefer sentences with more words (simple heuristic)
        scored_sentences = []
        for i, sentence in enumerate(sentences):
            word_count = len(sentence.split())
            # Prefer sentences from beginning and middle
            position_score = 1.0 if i < len(sentences) // 3 else 0.5
            score = word_count * position_score
            scored_sentences.append((score, i, sentence))

        # Sort by score and take top N, then sort by original position
        top_sentences = sorted(scored_sentences, key=lambda x: x[0], reverse=True)[:num_sentences]
        top_sentences = sorted(top_sentences, key=lambda x: x[1])

        return '. '.join([s[2] for s in top_sentences]) + '.'

    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Perform basic sentiment analysis using keyword matching.

        Args:
            text: Input text to analyze

        Returns:
            Dictionary with sentiment analysis results
        """
        # Simple positive and negative word lists
        positive_words = {
            'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
            'positive', 'success', 'successful', 'benefit', 'advantage',
            'improvement', 'better', 'best', 'happy', 'pleased', 'satisfied'
        }
        
        negative_words = {
            'bad', 'poor', 'terrible', 'awful', 'horrible', 'negative',
            'failure', 'failed', 'problem', 'issue', 'disadvantage',
            'worse', 'worst', 'unhappy', 'disappointed', 'unsatisfied'
        }

        # Convert to lowercase and split
        words = set(re.findall(r'\b[a-z]+\b', text.lower()))

        # Count positive and negative words
        positive_count = len(words.intersection(positive_words))
        negative_count = len(words.intersection(negative_words))

        # Determine overall sentiment
        if positive_count > negative_count:
            sentiment = 'positive'
        elif negative_count > positive_count:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'

        return {
            'sentiment': sentiment,
            'positive_count': positive_count,
            'negative_count': negative_count,
            'confidence': abs(positive_count - negative_count) / max(len(words), 1)
        }

    def analyze(self, text: str) -> Dict[str, Any]:
        """
        Perform comprehensive text analysis.

        Args:
            text: Input text to analyze

        Returns:
            Dictionary containing all analysis results
        """
        return {
            'text_length': len(text),
            'word_count': len(text.split()),
            'entities': self.extract_entities(text),
            'keywords': self.extract_keywords(text),
            'summary': self.summarize_text(text),
            'sentiment': self.analyze_sentiment(text)
        }
