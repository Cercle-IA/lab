"""
Text Eval - A comprehensive text evaluation framework

This package provides tools for evaluating text quality, readability,
coherence, and safety for both AI-generated and human-written content.
"""

from .evaluator import TextEvaluator
from .metrics import (
    ReadabilityMetrics,
    CoherenceMetrics,
    SentimentMetrics,
    BiasMetrics,
)
from .report import EvaluationReport

__version__ = "0.1.0"
__all__ = [
    "TextEvaluator",
    "ReadabilityMetrics",
    "CoherenceMetrics",
    "SentimentMetrics",
    "BiasMetrics",
    "EvaluationReport",
]
