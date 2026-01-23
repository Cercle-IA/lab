"""Tests for individual metric classes."""

import pytest
from text_eval.metrics import (
    ReadabilityMetrics,
    CoherenceMetrics,
    SentimentMetrics,
    BiasMetrics,
)


class TestReadabilityMetrics:
    """Test cases for ReadabilityMetrics."""

    def test_evaluate_simple_text(self):
        """Test readability evaluation of simple text."""
        metric = ReadabilityMetrics()
        text = "The cat sat on the mat. It was a sunny day."
        result = metric.evaluate(text)

        assert "flesch_reading_ease" in result
        assert "flesch_kincaid_grade" in result
        assert "reading_level" in result
        assert "word_count" in result
        assert "sentence_count" in result

    def test_reading_level_categorization(self):
        """Test reading level categorization."""
        metric = ReadabilityMetrics()

        # Very easy text
        assert metric._get_reading_level(95) == "Very Easy"
        # Standard text
        assert metric._get_reading_level(65) == "Standard"
        # Difficult text
        assert metric._get_reading_level(35) == "Difficult"

    def test_avg_words_per_sentence(self):
        """Test average words per sentence calculation."""
        metric = ReadabilityMetrics()
        text = "Short. A bit longer now. This is even longer than before."
        avg = metric._avg_words_per_sentence(text)
        assert avg > 0


class TestCoherenceMetrics:
    """Test cases for CoherenceMetrics."""

    def test_evaluate_simple_text(self):
        """Test coherence evaluation."""
        metric = CoherenceMetrics()
        text = "This is a test. This test is simple. Simple tests are good."
        result = metric.evaluate(text)

        assert "sentence_count" in result
        assert "paragraph_count" in result
        assert "lexical_diversity" in result
        assert "coherence_score" in result

    def test_lexical_diversity(self):
        """Test lexical diversity calculation."""
        metric = CoherenceMetrics()

        # High diversity
        diverse_text = "The quick brown fox jumps over lazy dogs"
        diversity = metric._lexical_diversity(diverse_text)
        assert diversity > 0.8

        # Low diversity
        repetitive_text = "test test test test test"
        diversity = metric._lexical_diversity(repetitive_text)
        assert diversity < 0.5

    def test_transition_words(self):
        """Test transition word counting."""
        metric = CoherenceMetrics()
        text = "However, this is important. Therefore, we must act."
        count = metric._count_transition_words(text)
        assert count == 2

    def test_coherence_score(self):
        """Test coherence score calculation."""
        metric = CoherenceMetrics()

        # Related sentences
        sentences = [
            "The dog is happy",
            "The happy dog runs",
            "Running makes the dog tired",
        ]
        score = metric._calculate_coherence_score(sentences)
        assert score > 0


class TestSentimentMetrics:
    """Test cases for SentimentMetrics."""

    def test_evaluate_positive_text(self):
        """Test sentiment evaluation of positive text."""
        metric = SentimentMetrics()
        text = "This is great! I love it. Everything is wonderful and amazing."
        result = metric.evaluate(text)

        assert result["sentiment"] == "positive"
        assert result["polarity"] > 0

    def test_evaluate_negative_text(self):
        """Test sentiment evaluation of negative text."""
        metric = SentimentMetrics()
        text = "This is terrible. I hate it. Everything is awful and horrible."
        result = metric.evaluate(text)

        assert result["sentiment"] == "negative"
        assert result["polarity"] < 0

    def test_evaluate_neutral_text(self):
        """Test sentiment evaluation of neutral text."""
        metric = SentimentMetrics()
        text = "The meeting is scheduled for Tuesday at 3pm in room 204."
        result = metric.evaluate(text)

        assert result["sentiment"] == "neutral"

    def test_emotional_intensity(self):
        """Test emotional intensity calculation."""
        metric = SentimentMetrics()

        # High intensity
        intense_text = "WOW! This is AMAZING! Really?!"
        result = metric.evaluate(intense_text)
        assert result["emotional_intensity"] > 0.5

        # Low intensity
        calm_text = "This is a statement."
        result = metric.evaluate(calm_text)
        assert result["emotional_intensity"] < 0.5

    def test_subjectivity(self):
        """Test subjectivity calculation."""
        metric = SentimentMetrics()

        # Subjective text
        subjective = "I think this might be good. It seems nice to me."
        result = metric.evaluate(subjective)
        assert result["subjectivity"] > 0

        # Objective text
        objective = "The temperature is 20 degrees. The time is 3pm."
        result = metric.evaluate(objective)
        assert result["subjectivity"] == 0


class TestBiasMetrics:
    """Test cases for BiasMetrics."""

    def test_evaluate_neutral_text(self):
        """Test bias evaluation of neutral text."""
        metric = BiasMetrics()
        text = "The meeting was productive. Everyone contributed ideas."
        result = metric.evaluate(text)

        assert "gender_bias_score" in result
        assert "bias_warning" in result
        assert result["bias_warning"] == "No significant bias detected"

    def test_gender_bias_detection(self):
        """Test gender bias detection."""
        metric = BiasMetrics()

        # Balanced text
        balanced = "He and she worked together. The man and woman collaborated."
        words = balanced.lower().split()
        score = metric._check_gender_bias(words)
        assert score < 0.5

        # Imbalanced text
        imbalanced = "He did his work. He finished his task. He completed his project."
        words = imbalanced.lower().split()
        score = metric._check_gender_bias(words)
        assert score > 0.5

    def test_absolute_language_detection(self):
        """Test absolute language detection."""
        metric = BiasMetrics()

        # Text with absolute language
        absolute = "You should always do this. Never do that. All people agree."
        score = metric._check_absolute_language(absolute)
        assert score > 0

    def test_loaded_language_detection(self):
        """Test loaded language detection."""
        metric = BiasMetrics()

        # Neutral language
        neutral = ["meeting", "discussion", "plan", "work"]
        score = metric._check_loaded_language(neutral)
        assert score == 0

        # Loaded language
        loaded = ["destroy", "attack", "crisis", "catastrophe"]
        score = metric._check_loaded_language(loaded)
        assert score > 0

    def test_stereotype_detection(self):
        """Test stereotype pattern detection."""
        metric = BiasMetrics()

        # Text without stereotypes
        neutral = "People have diverse characteristics and abilities."
        count = metric._check_stereotypes(neutral)
        assert count == 0

        # Text with potential stereotypes
        stereotyped = "All men are naturally strong. Every woman is emotional."
        count = metric._check_stereotypes(stereotyped)
        assert count > 0
