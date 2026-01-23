"""
Example demonstrating batch evaluation of multiple texts.

This example shows how to efficiently evaluate multiple texts at once.
"""

from text_eval import TextEvaluator


def main():
    evaluator = TextEvaluator(enable_bias=True, enable_sentiment=True)

    # Multiple texts to evaluate
    texts = [
        """
        The new product is absolutely amazing! Everyone loves it and it's
        the best thing we've ever created. You'll never find anything better.
        """,
        """
        Our latest product has received positive feedback from many customers.
        It incorporates several improvements based on user research and testing.
        We believe it represents a meaningful step forward for our product line.
        """,
        """
        Machine learning models require careful evaluation. Different metrics
        measure different aspects of performance. It's important to select
        appropriate evaluation criteria based on the specific use case and
        potential impacts.
        """,
    ]

    labels = ["Marketing Copy", "Product Update", "Technical Documentation"]

    print("Batch Evaluation of Multiple Texts")
    print("=" * 60)

    # Evaluate all texts
    reports = evaluator.evaluate_batch(texts)

    # Display summary for each text
    for i, (report, label) in enumerate(zip(reports, labels)):
        print(f"\n{'='*60}")
        print(f"TEXT {i+1}: {label}")
        print(f"{'='*60}\n")

        # Show key metrics
        sentiment = report.get_score("sentiment", "sentiment")
        polarity = report.get_score("sentiment", "polarity")
        emotional_intensity = report.get_score("sentiment", "emotional_intensity")

        print(f"Sentiment: {sentiment}")
        print(f"Polarity: {polarity:.2f}")
        print(f"Emotional Intensity: {emotional_intensity:.2f}")

        if report.has_warnings():
            print("\nWarnings:")
            for warning in report.get_warnings():
                print(f"  ⚠️  {warning}")

    # Compare results
    print(f"\n{'='*60}")
    print("COMPARISON SUMMARY")
    print(f"{'='*60}\n")

    for i, (report, label) in enumerate(zip(reports, labels)):
        bias_warning = report.get_score("bias", "bias_warning")
        emotional_intensity = report.get_score("sentiment", "emotional_intensity")

        print(f"{label}:")
        print(f"  Emotional Intensity: {emotional_intensity:.2f}")
        print(f"  Bias Status: {bias_warning}")
        print()


if __name__ == "__main__":
    main()
