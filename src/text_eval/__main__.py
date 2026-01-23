"""
Command-line interface for Text Eval.

Allows running text evaluation from the command line.
"""

import argparse
import sys
from pathlib import Path
from .evaluator import TextEvaluator


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Text Eval - Evaluate text quality, readability, and safety"
    )

    parser.add_argument("text", nargs="?", help="Text to evaluate (or use --file)")

    parser.add_argument(
        "-f", "--file", type=str, help="Path to file containing text to evaluate"
    )

    parser.add_argument(
        "-o",
        "--output",
        type=str,
        help="Output file path (default: print to stdout)",
    )

    parser.add_argument(
        "--format",
        type=str,
        choices=["json", "txt"],
        default="txt",
        help="Output format (default: txt)",
    )

    parser.add_argument(
        "--no-readability",
        action="store_true",
        help="Disable readability metrics",
    )

    parser.add_argument(
        "--no-coherence", action="store_true", help="Disable coherence metrics"
    )

    parser.add_argument(
        "--no-sentiment", action="store_true", help="Disable sentiment analysis"
    )

    parser.add_argument(
        "--no-bias", action="store_true", help="Disable bias detection"
    )

    args = parser.parse_args()

    # Get text to evaluate
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = args.text
    else:
        print("Error: Please provide text or use --file", file=sys.stderr)
        parser.print_help()
        sys.exit(1)

    # Initialize evaluator with selected metrics
    evaluator = TextEvaluator(
        enable_readability=not args.no_readability,
        enable_coherence=not args.no_coherence,
        enable_sentiment=not args.no_sentiment,
        enable_bias=not args.no_bias,
    )

    # Evaluate
    try:
        report = evaluator.evaluate(text)
    except Exception as e:
        print(f"Error evaluating text: {e}", file=sys.stderr)
        sys.exit(1)

    # Output results
    if args.output:
        try:
            report.save(args.output, format=args.format)
            print(f"Report saved to {args.output}")
        except Exception as e:
            print(f"Error saving report: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        if args.format == "json":
            print(report.to_json())
        else:
            print(report.summary())


if __name__ == "__main__":
    main()
