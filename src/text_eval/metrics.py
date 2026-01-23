"""
Individual metric implementations for text evaluation.
"""

import re
from typing import Dict, Any, List
from collections import Counter
import textstat


class ReadabilityMetrics:
    """
    Evaluate text readability using various established metrics.
    """

    def evaluate(self, text: str) -> Dict[str, Any]:
        """
        Calculate readability metrics for the given text.

        Returns:
            Dictionary containing various readability scores
        """
        return {
            "flesch_reading_ease": textstat.flesch_reading_ease(text),
            "flesch_kincaid_grade": textstat.flesch_kincaid_grade(text),
            "gunning_fog": textstat.gunning_fog(text),
            "smog_index": textstat.smog_index(text),
            "automated_readability_index": textstat.automated_readability_index(text),
            "coleman_liau_index": textstat.coleman_liau_index(text),
            "reading_level": self._get_reading_level(
                textstat.flesch_reading_ease(text)
            ),
            "word_count": textstat.lexicon_count(text, removepunct=True),
            "sentence_count": textstat.sentence_count(text),
            "avg_words_per_sentence": self._avg_words_per_sentence(text),
        }

    def _get_reading_level(self, flesch_score: float) -> str:
        """Categorize reading level based on Flesch Reading Ease score."""
        if flesch_score >= 90:
            return "Very Easy"
        elif flesch_score >= 80:
            return "Easy"
        elif flesch_score >= 70:
            return "Fairly Easy"
        elif flesch_score >= 60:
            return "Standard"
        elif flesch_score >= 50:
            return "Fairly Difficult"
        elif flesch_score >= 30:
            return "Difficult"
        else:
            return "Very Difficult"

    def _avg_words_per_sentence(self, text: str) -> float:
        """Calculate average words per sentence."""
        word_count = textstat.lexicon_count(text, removepunct=True)
        sentence_count = textstat.sentence_count(text)
        return word_count / sentence_count if sentence_count > 0 else 0


class CoherenceMetrics:
    """
    Evaluate text coherence and structure.
    """

    def evaluate(self, text: str) -> Dict[str, Any]:
        """
        Calculate coherence metrics for the given text.

        Returns:
            Dictionary containing coherence analysis
        """
        sentences = self._split_sentences(text)
        paragraphs = self._split_paragraphs(text)

        return {
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "avg_sentence_length": self._avg_sentence_length(sentences),
            "sentence_length_variance": self._sentence_length_variance(sentences),
            "lexical_diversity": self._lexical_diversity(text),
            "transition_words": self._count_transition_words(text),
            "coherence_score": self._calculate_coherence_score(sentences),
        }

    def _split_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        return [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]

    def _split_paragraphs(self, text: str) -> List[str]:
        """Split text into paragraphs."""
        return [p.strip() for p in text.split("\n\n") if p.strip()]

    def _avg_sentence_length(self, sentences: List[str]) -> float:
        """Calculate average sentence length in words."""
        if not sentences:
            return 0
        total_words = sum(len(s.split()) for s in sentences)
        return total_words / len(sentences)

    def _sentence_length_variance(self, sentences: List[str]) -> float:
        """Calculate variance in sentence lengths."""
        if not sentences:
            return 0
        lengths = [len(s.split()) for s in sentences]
        avg = sum(lengths) / len(lengths)
        variance = sum((x - avg) ** 2 for x in lengths) / len(lengths)
        return variance

    def _lexical_diversity(self, text: str) -> float:
        """Calculate lexical diversity (unique words / total words)."""
        words = re.findall(r"\b\w+\b", text.lower())
        if not words:
            return 0
        return len(set(words)) / len(words)

    def _count_transition_words(self, text: str) -> int:
        """Count transition words in the text."""
        transition_words = {
            "however",
            "therefore",
            "moreover",
            "furthermore",
            "consequently",
            "nevertheless",
            "meanwhile",
            "additionally",
            "similarly",
            "conversely",
            "thus",
            "hence",
            "accordingly",
            "besides",
            "likewise",
        }
        words = re.findall(r"\b\w+\b", text.lower())
        return sum(1 for word in words if word in transition_words)

    def _calculate_coherence_score(self, sentences: List[str]) -> float:
        """
        Calculate a simple coherence score based on lexical overlap between sentences.
        Score ranges from 0 to 1, higher is better.
        """
        if len(sentences) < 2:
            return 1.0

        overlaps = []
        for i in range(len(sentences) - 1):
            words1 = set(re.findall(r"\b\w+\b", sentences[i].lower()))
            words2 = set(re.findall(r"\b\w+\b", sentences[i + 1].lower()))
            if words1 and words2:
                overlap = len(words1 & words2) / max(len(words1), len(words2))
                overlaps.append(overlap)

        return sum(overlaps) / len(overlaps) if overlaps else 0


class SentimentMetrics:
    """
    Analyze sentiment and tone of the text.
    """

    def evaluate(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of the given text.

        Returns:
            Dictionary containing sentiment analysis
        """
        words = re.findall(r"\b\w+\b", text.lower())

        positive_words = self._count_sentiment_words(words, "positive")
        negative_words = self._count_sentiment_words(words, "negative")

        total_sentiment_words = positive_words + negative_words
        if total_sentiment_words > 0:
            polarity = (positive_words - negative_words) / total_sentiment_words
        else:
            polarity = 0

        return {
            "polarity": polarity,
            "sentiment": self._categorize_sentiment(polarity),
            "positive_word_count": positive_words,
            "negative_word_count": negative_words,
            "subjectivity": self._calculate_subjectivity(words),
            "emotional_intensity": self._calculate_emotional_intensity(text),
        }

    def _count_sentiment_words(self, words: List[str], sentiment: str) -> int:
        """Count positive or negative sentiment words."""
        positive = {
            "good",
            "great",
            "excellent",
            "amazing",
            "wonderful",
            "fantastic",
            "positive",
            "happy",
            "love",
            "best",
            "perfect",
            "beautiful",
            "brilliant",
            "awesome",
            "pleased",
        }
        negative = {
            "bad",
            "terrible",
            "awful",
            "horrible",
            "poor",
            "negative",
            "sad",
            "hate",
            "worst",
            "ugly",
            "wrong",
            "failed",
            "failure",
            "disappointed",
            "angry",
        }

        word_set = positive if sentiment == "positive" else negative
        return sum(1 for word in words if word in word_set)

    def _categorize_sentiment(self, polarity: float) -> str:
        """Categorize sentiment based on polarity score."""
        if polarity > 0.2:
            return "positive"
        elif polarity < -0.2:
            return "negative"
        else:
            return "neutral"

    def _calculate_subjectivity(self, words: List[str]) -> float:
        """Calculate subjectivity score (subjective words / total words)."""
        subjective_words = {
            "think",
            "believe",
            "feel",
            "seem",
            "probably",
            "maybe",
            "perhaps",
            "might",
            "could",
            "should",
            "opinion",
            "view",
            "personally",
        }
        if not words:
            return 0
        return sum(1 for word in words if word in subjective_words) / len(words)

    def _calculate_emotional_intensity(self, text: str) -> float:
        """Calculate emotional intensity based on punctuation and capitalization."""
        exclamation_count = text.count("!")
        question_count = text.count("?")
        caps_words = len(re.findall(r"\b[A-Z]{2,}\b", text))

        total_sentences = len(re.split(r"[.!?]+", text))
        if total_sentences == 0:
            return 0

        intensity = (exclamation_count + question_count + caps_words) / total_sentences
        return min(intensity, 1.0)


class BiasMetrics:
    """
    Detect potential bias in text.
    """

    def evaluate(self, text: str) -> Dict[str, Any]:
        """
        Analyze text for potential bias indicators.

        Returns:
            Dictionary containing bias analysis
        """
        words = re.findall(r"\b\w+\b", text.lower())

        return {
            "gender_bias_score": self._check_gender_bias(words),
            "absolute_language_score": self._check_absolute_language(text),
            "loaded_language_score": self._check_loaded_language(words),
            "stereotype_indicators": self._check_stereotypes(text),
            "bias_warning": self._generate_bias_warning(words, text),
        }

    def _check_gender_bias(self, words: List[str]) -> float:
        """Check for gender bias in word usage."""
        masculine = {"he", "him", "his", "man", "men", "male", "gentleman"}
        feminine = {"she", "her", "hers", "woman", "women", "female", "lady"}

        masc_count = sum(1 for word in words if word in masculine)
        fem_count = sum(1 for word in words if word in feminine)

        total = masc_count + fem_count
        if total == 0:
            return 0

        imbalance = abs(masc_count - fem_count) / total
        return imbalance

    def _check_absolute_language(self, text: str) -> float:
        """Check for absolute language that may indicate bias."""
        absolute_words = {
            "always",
            "never",
            "all",
            "none",
            "every",
            "completely",
            "totally",
            "absolutely",
            "impossible",
            "certain",
        }
        words = re.findall(r"\b\w+\b", text.lower())
        if not words:
            return 0
        return sum(1 for word in words if word in absolute_words) / len(words)

    def _check_loaded_language(self, words: List[str]) -> float:
        """Check for emotionally loaded language."""
        loaded_words = {
            "destroy",
            "attack",
            "threaten",
            "disaster",
            "crisis",
            "catastrophe",
            "radical",
            "extreme",
            "dangerous",
            "threat",
        }
        if not words:
            return 0
        return sum(1 for word in words if word in loaded_words) / len(words)

    def _check_stereotypes(self, text: str) -> int:
        """Check for common stereotype patterns."""
        stereotype_patterns = [
            r"\b(all|every|most)\s+(men|women|boys|girls)\s+(are|do|have)\b",
            r"\b(typical|naturally|obviously)\s+(masculine|feminine|male|female)\b",
        ]
        count = 0
        for pattern in stereotype_patterns:
            count += len(re.findall(pattern, text.lower()))
        return count

    def _generate_bias_warning(self, words: List[str], text: str) -> str:
        """Generate a warning message if significant bias is detected."""
        warnings = []

        if self._check_gender_bias(words) > 0.5:
            warnings.append("High gender imbalance detected")

        if self._check_absolute_language(text) > 0.1:
            warnings.append("High use of absolute language")

        if self._check_loaded_language(words) > 0.05:
            warnings.append("Emotionally loaded language detected")

        if self._check_stereotypes(text) > 0:
            warnings.append("Potential stereotype patterns found")

        return "; ".join(warnings) if warnings else "No significant bias detected"
