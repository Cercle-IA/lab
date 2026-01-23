"""Tests for the EvaluationReport class."""

import pytest
import json
import os
from text_eval.report import EvaluationReport


class TestEvaluationReport:
    """Test cases for EvaluationReport."""

    @pytest.fixture
    def sample_results(self):
        """Sample evaluation results for testing."""
        return {
            "readability": {
                "flesch_reading_ease": 65.5,
                "reading_level": "Standard",
                "word_count": 50,
            },
            "sentiment": {"sentiment": "positive", "polarity": 0.3},
            "bias": {"bias_warning": "No significant bias detected"},
        }

    @pytest.fixture
    def sample_report(self, sample_results):
        """Create a sample report for testing."""
        return EvaluationReport(
            text="This is a test text.",
            results=sample_results,
            context="Test context",
            metadata={"source": "test"},
        )

    def test_initialization(self, sample_results):
        """Test report initialization."""
        report = EvaluationReport(
            text="Test text", results=sample_results, context="Context"
        )

        assert report.text == "Test text"
        assert report.results == sample_results
        assert report.context == "Context"

    def test_summary_generation(self, sample_report):
        """Test summary generation."""
        summary = sample_report.summary()

        assert isinstance(summary, str)
        assert "TEXT EVALUATION REPORT" in summary
        assert "Test context" in summary

    def test_to_dict(self, sample_report):
        """Test conversion to dictionary."""
        result = sample_report.to_dict()

        assert "text" in result
        assert "results" in result
        assert "assessment" in result
        assert result["text"] == "This is a test text."

    def test_to_json(self, sample_report):
        """Test conversion to JSON."""
        json_str = sample_report.to_json()

        # Verify it's valid JSON
        data = json.loads(json_str)
        assert "text" in data
        assert "results" in data

    def test_get_score(self, sample_report):
        """Test getting specific scores."""
        score = sample_report.get_score("readability", "flesch_reading_ease")
        assert score == 65.5

        sentiment = sample_report.get_score("sentiment", "sentiment")
        assert sentiment == "positive"

    def test_get_score_nonexistent(self, sample_report):
        """Test getting nonexistent score returns None."""
        score = sample_report.get_score("nonexistent", "metric")
        assert score is None

    def test_has_warnings_false(self, sample_report):
        """Test has_warnings returns False for clean report."""
        assert not sample_report.has_warnings()

    def test_has_warnings_true(self):
        """Test has_warnings returns True when warnings present."""
        results = {
            "bias": {
                "bias_warning": "High gender imbalance detected; High use of absolute language"
            }
        }
        report = EvaluationReport(text="Test", results=results)

        assert report.has_warnings()

    def test_get_warnings(self):
        """Test getting warnings list."""
        results = {
            "bias": {"bias_warning": "High gender imbalance detected"}
        }
        report = EvaluationReport(text="Test", results=results)

        warnings = report.get_warnings()
        assert len(warnings) > 0
        assert "gender imbalance" in warnings[0].lower()

    def test_save_json(self, sample_report, tmp_path):
        """Test saving report as JSON."""
        filepath = tmp_path / "test_report.json"
        sample_report.save(str(filepath), format="json")

        assert filepath.exists()

        # Verify content
        with open(filepath, "r") as f:
            data = json.load(f)
            assert "text" in data
            assert "results" in data

    def test_save_txt(self, sample_report, tmp_path):
        """Test saving report as text."""
        filepath = tmp_path / "test_report.txt"
        sample_report.save(str(filepath), format="txt")

        assert filepath.exists()

        # Verify content
        with open(filepath, "r") as f:
            content = f.read()
            assert "TEXT EVALUATION REPORT" in content

    def test_assessment_generation(self, sample_results):
        """Test assessment generation."""
        report = EvaluationReport(text="Test", results=sample_results)
        assessment = report._generate_assessment()

        assert isinstance(assessment, list)
        assert len(assessment) > 0

    def test_metadata_preservation(self):
        """Test that metadata is preserved."""
        metadata = {"source": "test", "timestamp": "2026-01-23", "author": "tester"}
        report = EvaluationReport(text="Test", results={}, metadata=metadata)

        assert report.metadata == metadata

        # Check it's in to_dict output
        report_dict = report.to_dict()
        assert report_dict["metadata"] == metadata
