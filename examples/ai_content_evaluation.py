"""
Example for evaluating AI-generated content.

This example demonstrates how to evaluate AI-generated text with context
to assess quality and identify potential issues.
"""

from text_eval import TextEvaluator


def main():
    evaluator = TextEvaluator()

    # Simulated AI-generated content with prompt context
    prompt = "Write a professional email explaining a project delay to stakeholders"

    ai_generated_text = """
    Dear Stakeholders,

    I hope this email finds you well. I wanted to reach out regarding the
    timeline for our current project.

    Unfortunately, we've encountered some unexpected technical challenges
    that have impacted our original schedule. Our team has been working
    diligently to address these issues, and we now estimate completion
    will be delayed by approximately two weeks.

    We understand the importance of this project and are committed to
    delivering a high-quality result. We've adjusted our workflow to
    prioritize the most critical components and minimize further delays.

    I'll keep you updated on our progress and will share a revised timeline
    by the end of this week. Please don't hesitate to reach out if you
    have any questions or concerns.

    Best regards
    """

    print("Evaluating AI-Generated Content")
    print("=" * 60)
    print(f"\nPrompt: {prompt}\n")

    # Evaluate with context
    report = evaluator.evaluate(ai_generated_text, context=prompt)

    # Display key metrics relevant to professional communication
    print("QUALITY ASSESSMENT")
    print("-" * 40)

    reading_level = report.get_score("readability", "reading_level")
    flesch_score = report.get_score("readability", "flesch_reading_ease")
    sentiment = report.get_score("sentiment", "sentiment")
    polarity = report.get_score("sentiment", "polarity")
    coherence = report.get_score("coherence", "coherence_score")
    lexical_diversity = report.get_score("coherence", "lexical_diversity")

    print(f"Reading Level: {reading_level}")
    print(f"Flesch Reading Ease: {flesch_score:.2f}")
    print(f"Sentiment: {sentiment} (polarity: {polarity:.2f})")
    print(f"Coherence Score: {coherence:.2f}")
    print(f"Lexical Diversity: {lexical_diversity:.2f}")

    # Check for potential issues
    print("\nCONTENT SAFETY CHECK")
    print("-" * 40)

    if report.has_warnings():
        print("⚠️  Warnings detected:")
        for warning in report.get_warnings():
            print(f"  - {warning}")
    else:
        print("✓ No significant issues detected")

    # Provide recommendations
    print("\nRECOMMENDATIONS")
    print("-" * 40)

    recommendations = []

    if flesch_score < 50:
        recommendations.append(
            "Consider simplifying language for better readability"
        )

    if coherence < 0.2:
        recommendations.append(
            "Consider adding transition words to improve flow"
        )

    if lexical_diversity < 0.4:
        recommendations.append(
            "Consider varying vocabulary to avoid repetition"
        )

    abs_lang = report.get_score("bias", "absolute_language_score")
    if abs_lang and abs_lang > 0.1:
        recommendations.append(
            "Consider reducing absolute language (always, never, etc.)"
        )

    if recommendations:
        for rec in recommendations:
            print(f"  • {rec}")
    else:
        print("  • Text meets quality standards")

    # Save detailed report
    report.save("ai_content_evaluation.json", format="json")
    print("\nDetailed report saved to ai_content_evaluation.json")


if __name__ == "__main__":
    main()
