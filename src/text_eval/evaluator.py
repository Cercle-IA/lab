"""
Main text evaluator class that orchestrates different evaluation metrics.
"""

from typing import Dict, List, Optional, Any
from .metrics import (
    ReadabilityMetrics,
    CoherenceMetrics,
    SentimentMetrics,
    BiasMetrics,
)
from .report import EvaluationReport


class TextEvaluator:
    """
    Main class for evaluating text quality across multiple dimensions.

    This evaluator assesses text on various metrics including readability,
    coherence, sentiment, and potential bias.

    Example:
        >>> evaluator = TextEvaluator()
        >>> text = "This is a sample text to evaluate."
        >>> report = evaluator.evaluate(text)
        >>> print(report.summary())
    """

    def __init__(
        self,
        enable_readability: bool = True,
        enable_coherence: bool = True,
        enable_sentiment: bool = True,
        enable_bias: bool = True,
    ):
        """
        Initialize the text evaluator with specific metrics.

        Args:
            enable_readability: Enable readability metrics
            enable_coherence: Enable coherence metrics
            enable_sentiment: Enable sentiment analysis
            enable_bias: Enable bias detection
        """
        self.metrics = {}

        if enable_readability:
            self.metrics["readability"] = ReadabilityMetrics()
        if enable_coherence:
            self.metrics["coherence"] = CoherenceMetrics()
        if enable_sentiment:
            self.metrics["sentiment"] = SentimentMetrics()
        if enable_bias:
            self.metrics["bias"] = BiasMetrics()

    def evaluate(
        self,
        text: str,
        context: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> EvaluationReport:
        """
        Evaluate the given text across all enabled metrics.

        Args:
            text: The text to evaluate
            context: Optional context for the text (e.g., prompt for AI-generated text)
            metadata: Optional metadata about the text

        Returns:
            An EvaluationReport containing all evaluation results
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        results = {}

        for metric_name, metric in self.metrics.items():
            try:
                results[metric_name] = metric.evaluate(text)
            except Exception as e:
                results[metric_name] = {"error": str(e)}

        return EvaluationReport(
            text=text,
            results=results,
            context=context,
            metadata=metadata or {},
        )

    def evaluate_batch(
        self,
        texts: List[str],
        contexts: Optional[List[str]] = None,
    ) -> List[EvaluationReport]:
        """
        Evaluate multiple texts in batch.

        Args:
            texts: List of texts to evaluate
            contexts: Optional list of contexts for each text

        Returns:
            List of EvaluationReport objects
        """
        if contexts and len(contexts) != len(texts):
            raise ValueError("Number of contexts must match number of texts")

        reports = []
        for i, text in enumerate(texts):
            context = contexts[i] if contexts else None
            reports.append(self.evaluate(text, context))

        return reports

    def compare(
        self,
        text1: str,
        text2: str,
        labels: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Compare two texts across all metrics.

        Args:
            text1: First text to compare
            text2: Second text to compare
            labels: Optional labels for the texts (default: ["Text 1", "Text 2"])

        Returns:
            Dictionary containing comparison results
        """
        if not labels:
            labels = ["Text 1", "Text 2"]

        report1 = self.evaluate(text1)
        report2 = self.evaluate(text2)

        comparison = {
            "texts": {labels[0]: text1, labels[1]: text2},
            "metrics": {},
        }

        for metric_name in self.metrics.keys():
            if metric_name in report1.results and metric_name in report2.results:
                comparison["metrics"][metric_name] = {
                    labels[0]: report1.results[metric_name],
                    labels[1]: report2.results[metric_name],
                }

        return comparison
