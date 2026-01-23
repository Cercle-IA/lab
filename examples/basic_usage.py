"""
Basic usage example for Text Eval.

This example demonstrates how to evaluate a single text and display the results.
"""

from text_eval import TextEvaluator


def main():
    # Initialize the evaluator with all metrics enabled
    evaluator = TextEvaluator()

    # Sample text to evaluate
    text = """
    Artificial intelligence has revolutionized many aspects of modern life.
    From healthcare to transportation, AI systems are becoming increasingly
    sophisticated and capable. However, it's important to consider the ethical
    implications of these technologies as they continue to evolve.

    Machine learning algorithms can now diagnose diseases, drive cars, and
    even create art. These advancements bring tremendous benefits but also
    raise important questions about privacy, fairness, and accountability.
    """

    print("Evaluating text...")
    print("=" * 60)

    # Evaluate the text
    report = evaluator.evaluate(text)

    # Display the full summary
    print(report.summary())

    # Access specific metrics
    print("\nSpecific Metric Examples:")
    print("-" * 40)

    readability_score = report.get_score("readability", "flesch_reading_ease")
    reading_level = report.get_score("readability", "reading_level")
    sentiment = report.get_score("sentiment", "sentiment")
    coherence = report.get_score("coherence", "coherence_score")

    print(f"Flesch Reading Ease: {readability_score:.2f}")
    print(f"Reading Level: {reading_level}")
    print(f"Sentiment: {sentiment}")
    print(f"Coherence Score: {coherence:.2f}")

    # Check for warnings
    if report.has_warnings():
        print("\nWarnings:")
        for warning in report.get_warnings():
            print(f"  ⚠️  {warning}")
    else:
        print("\n✓ No warnings detected")

    # Save reports in different formats
    print("\nSaving reports...")
    report.save("output_report.json", format="json")
    report.save("output_report.txt", format="txt")
    print("Reports saved to output_report.json and output_report.txt")


if __name__ == "__main__":
    main()
