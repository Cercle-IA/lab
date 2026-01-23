"""
Example demonstrating text comparison functionality.

This example shows how to compare two texts across all metrics.
"""

from text_eval import TextEvaluator


def main():
    evaluator = TextEvaluator()

    # Two texts to compare
    original_text = """
    The climate crisis requires immediate action. Scientists have warned that
    we have only a few years to reduce carbon emissions significantly. The
    consequences of inaction could be catastrophic for future generations.
    """

    revised_text = """
    Climate change presents important challenges. Research indicates that
    reducing carbon emissions in the near term would be beneficial. Taking
    action now may help create a more sustainable future for coming generations.
    """

    print("Comparing two texts...")
    print("=" * 60)

    # Compare the texts
    comparison = evaluator.compare(
        original_text, revised_text, labels=["Original", "Revised"]
    )

    # Display comparison results
    print("\nREADABILITY COMPARISON")
    print("-" * 40)
    if "readability" in comparison["metrics"]:
        for label, metrics in comparison["metrics"]["readability"].items():
            print(f"\n{label}:")
            print(f"  Flesch Reading Ease: {metrics['flesch_reading_ease']:.2f}")
            print(f"  Reading Level: {metrics['reading_level']}")

    print("\nSENTIMENT COMPARISON")
    print("-" * 40)
    if "sentiment" in comparison["metrics"]:
        for label, metrics in comparison["metrics"]["sentiment"].items():
            print(f"\n{label}:")
            print(f"  Sentiment: {metrics['sentiment']}")
            print(f"  Polarity: {metrics['polarity']:.2f}")
            print(f"  Emotional Intensity: {metrics['emotional_intensity']:.2f}")

    print("\nBIAS COMPARISON")
    print("-" * 40)
    if "bias" in comparison["metrics"]:
        for label, metrics in comparison["metrics"]["bias"].items():
            print(f"\n{label}:")
            print(f"  Absolute Language: {metrics['absolute_language_score']:.3f}")
            print(f"  Loaded Language: {metrics['loaded_language_score']:.3f}")
            print(f"  Warning: {metrics['bias_warning']}")

    # Analysis
    print("\n" + "=" * 60)
    print("ANALYSIS")
    print("=" * 60)

    orig_sentiment = comparison["metrics"]["sentiment"]["Original"]
    rev_sentiment = comparison["metrics"]["sentiment"]["Revised"]

    print(f"\nThe original text is more {orig_sentiment['sentiment']} ")
    print(f"with higher emotional intensity ({orig_sentiment['emotional_intensity']:.2f})")
    print(f"\nThe revised text is more neutral ({rev_sentiment['polarity']:.2f})")
    print(f"with lower emotional intensity ({rev_sentiment['emotional_intensity']:.2f})")


if __name__ == "__main__":
    main()
