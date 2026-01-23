"""Tests for the TextEvaluator class."""

import pytest
from text_eval import TextEvaluator


class TestTextEvaluator:
    """Test cases for TextEvaluator."""

    def test_initialization_default(self):
        """Test default initialization with all metrics enabled."""
        evaluator = TextEvaluator()
        assert "readability" in evaluator.metrics
        assert "coherence" in evaluator.metrics
        assert "sentiment" in evaluator.metrics
        assert "bias" in evaluator.metrics

    def test_initialization_selective(self):
        """Test selective metric initialization."""
        evaluator = TextEvaluator(
            enable_readability=True,
            enable_coherence=False,
            enable_sentiment=False,
            enable_bias=False,
        )
        assert "readability" in evaluator.metrics
        assert "coherence" not in evaluator.metrics
        assert "sentiment" not in evaluator.metrics
        assert "bias" not in evaluator.metrics

    def test_evaluate_simple_text(self):
        """Test evaluation of simple text."""
        evaluator = TextEvaluator()
        text = "This is a simple sentence for testing."
        report = evaluator.evaluate(text)

        assert report.text == text
        assert "readability" in report.results
        assert "coherence" in report.results
        assert "sentiment" in report.results
        assert "bias" in report.results

    def test_evaluate_with_context(self):
        """Test evaluation with context."""
        evaluator = TextEvaluator()
        text = "This is the response."
        context = "This is the prompt."
        report = evaluator.evaluate(text, context=context)

        assert report.context == context

    def test_evaluate_with_metadata(self):
        """Test evaluation with metadata."""
        evaluator = TextEvaluator()
        text = "Test text."
        metadata = {"source": "test", "timestamp": "2026-01-23"}
        report = evaluator.evaluate(text, metadata=metadata)

        assert report.metadata == metadata

    def test_evaluate_empty_text(self):
        """Test that empty text raises ValueError."""
        evaluator = TextEvaluator()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            evaluator.evaluate("")

    def test_evaluate_whitespace_only(self):
        """Test that whitespace-only text raises ValueError."""
        evaluator = TextEvaluator()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            evaluator.evaluate("   \n  \t  ")

    def test_evaluate_batch(self):
        """Test batch evaluation."""
        evaluator = TextEvaluator()
        texts = [
            "First text to evaluate.",
            "Second text to evaluate.",
            "Third text to evaluate.",
        ]
        reports = evaluator.evaluate_batch(texts)

        assert len(reports) == 3
        for report in reports:
            assert "readability" in report.results

    def test_evaluate_batch_with_contexts(self):
        """Test batch evaluation with contexts."""
        evaluator = TextEvaluator()
        texts = ["Text one.", "Text two."]
        contexts = ["Context one.", "Context two."]
        reports = evaluator.evaluate_batch(texts, contexts=contexts)

        assert len(reports) == 2
        assert reports[0].context == contexts[0]
        assert reports[1].context == contexts[1]

    def test_evaluate_batch_mismatched_contexts(self):
        """Test that mismatched contexts raise ValueError."""
        evaluator = TextEvaluator()
        texts = ["Text one.", "Text two."]
        contexts = ["Context one."]

        with pytest.raises(ValueError, match="Number of contexts must match"):
            evaluator.evaluate_batch(texts, contexts=contexts)

    def test_compare_texts(self):
        """Test text comparison."""
        evaluator = TextEvaluator()
        text1 = "This is the first text."
        text2 = "This is the second text."

        comparison = evaluator.compare(text1, text2)

        assert "texts" in comparison
        assert "metrics" in comparison
        assert "Text 1" in comparison["texts"]
        assert "Text 2" in comparison["texts"]

    def test_compare_texts_with_labels(self):
        """Test text comparison with custom labels."""
        evaluator = TextEvaluator()
        text1 = "Original text."
        text2 = "Revised text."
        labels = ["Original", "Revised"]

        comparison = evaluator.compare(text1, text2, labels=labels)

        assert "Original" in comparison["texts"]
        assert "Revised" in comparison["texts"]

    def test_evaluate_long_text(self):
        """Test evaluation of longer text."""
        evaluator = TextEvaluator()
        text = " ".join(["This is a test sentence."] * 50)
        report = evaluator.evaluate(text)

        assert "readability" in report.results
        assert "error" not in report.results["readability"]
