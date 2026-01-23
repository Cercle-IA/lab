"""
Evaluation report generation and formatting.
"""

from typing import Dict, Any, Optional
import json


class EvaluationReport:
    """
    Container for evaluation results with formatting and export capabilities.
    """

    def __init__(
        self,
        text: str,
        results: Dict[str, Any],
        context: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        """
        Initialize an evaluation report.

        Args:
            text: The evaluated text
            results: Dictionary of evaluation results by metric
            context: Optional context for the text
            metadata: Optional metadata
        """
        self.text = text
        self.results = results
        self.context = context
        self.metadata = metadata or {}

    def summary(self) -> str:
        """
        Generate a human-readable summary of the evaluation.

        Returns:
            Formatted summary string
        """
        lines = ["=" * 60, "TEXT EVALUATION REPORT", "=" * 60, ""]

        # Text preview
        preview = self.text[:100] + "..." if len(self.text) > 100 else self.text
        lines.append(f"Text Preview: {preview}")
        lines.append(f"Text Length: {len(self.text)} characters")
        lines.append("")

        # Context if available
        if self.context:
            context_preview = (
                self.context[:100] + "..." if len(self.context) > 100 else self.context
            )
            lines.append(f"Context: {context_preview}")
            lines.append("")

        # Results by metric
        for metric_name, metric_results in self.results.items():
            lines.append(f"{metric_name.upper()}")
            lines.append("-" * 40)

            if isinstance(metric_results, dict):
                if "error" in metric_results:
                    lines.append(f"  Error: {metric_results['error']}")
                else:
                    for key, value in metric_results.items():
                        if isinstance(value, float):
                            lines.append(f"  {key}: {value:.2f}")
                        else:
                            lines.append(f"  {key}: {value}")
            lines.append("")

        # Overall assessment
        lines.append("OVERALL ASSESSMENT")
        lines.append("-" * 40)
        assessment = self._generate_assessment()
        lines.extend([f"  {line}" for line in assessment])
        lines.append("")

        lines.append("=" * 60)

        return "\n".join(lines)

    def _generate_assessment(self) -> list:
        """Generate an overall assessment based on the results."""
        assessment = []

        # Readability assessment
        if "readability" in self.results and "error" not in self.results["readability"]:
            reading_level = self.results["readability"].get("reading_level", "Unknown")
            assessment.append(f"Reading Level: {reading_level}")

        # Coherence assessment
        if "coherence" in self.results and "error" not in self.results["coherence"]:
            coherence_score = self.results["coherence"].get("coherence_score", 0)
            lexical_diversity = self.results["coherence"].get("lexical_diversity", 0)

            if coherence_score > 0.3:
                assessment.append("Text shows good coherence between sentences")
            elif coherence_score > 0.15:
                assessment.append("Text shows moderate coherence")
            else:
                assessment.append("Text coherence could be improved")

            if lexical_diversity > 0.6:
                assessment.append("High lexical diversity (varied vocabulary)")
            elif lexical_diversity > 0.4:
                assessment.append("Moderate lexical diversity")
            else:
                assessment.append("Low lexical diversity (repetitive vocabulary)")

        # Sentiment assessment
        if "sentiment" in self.results and "error" not in self.results["sentiment"]:
            sentiment = self.results["sentiment"].get("sentiment", "neutral")
            assessment.append(f"Overall sentiment: {sentiment}")

        # Bias assessment
        if "bias" in self.results and "error" not in self.results["bias"]:
            bias_warning = self.results["bias"].get("bias_warning", "")
            if bias_warning and bias_warning != "No significant bias detected":
                assessment.append(f"Bias warning: {bias_warning}")
            else:
                assessment.append("No significant bias detected")

        return assessment if assessment else ["Unable to generate assessment"]

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert report to dictionary format.

        Returns:
            Dictionary representation of the report
        """
        return {
            "text": self.text,
            "text_length": len(self.text),
            "context": self.context,
            "metadata": self.metadata,
            "results": self.results,
            "assessment": self._generate_assessment(),
        }

    def to_json(self, indent: int = 2) -> str:
        """
        Convert report to JSON format.

        Args:
            indent: Number of spaces for JSON indentation

        Returns:
            JSON string representation of the report
        """
        return json.dumps(self.to_dict(), indent=indent)

    def save(self, filepath: str, format: str = "json") -> None:
        """
        Save the report to a file.

        Args:
            filepath: Path to save the report
            format: Format to save in ('json' or 'txt')
        """
        with open(filepath, "w", encoding="utf-8") as f:
            if format == "json":
                f.write(self.to_json())
            else:
                f.write(self.summary())

    def get_score(self, metric: str, key: str) -> Optional[Any]:
        """
        Get a specific score from the results.

        Args:
            metric: Name of the metric (e.g., 'readability')
            key: Specific key within the metric results

        Returns:
            The requested score or None if not found
        """
        if metric in self.results and isinstance(self.results[metric], dict):
            return self.results[metric].get(key)
        return None

    def has_warnings(self) -> bool:
        """
        Check if the report contains any warnings.

        Returns:
            True if warnings are present
        """
        if "bias" in self.results and isinstance(self.results["bias"], dict):
            bias_warning = self.results["bias"].get("bias_warning", "")
            if bias_warning and bias_warning != "No significant bias detected":
                return True
        return False

    def get_warnings(self) -> list:
        """
        Get all warnings from the report.

        Returns:
            List of warning messages
        """
        warnings = []

        if "bias" in self.results and isinstance(self.results["bias"], dict):
            bias_warning = self.results["bias"].get("bias_warning", "")
            if bias_warning and bias_warning != "No significant bias detected":
                warnings.append(f"Bias: {bias_warning}")

        return warnings
