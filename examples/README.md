# Examples

This directory contains example scripts demonstrating various features of Text Eval.

## Running the Examples

First, make sure you have Text Eval installed:

```bash
pip install -e ..
```

Then you can run any example:

```bash
python basic_usage.py
python compare_texts.py
python batch_evaluation.py
python ai_content_evaluation.py
```

## Available Examples

### basic_usage.py
Demonstrates basic text evaluation with a single text. Shows how to:
- Initialize the evaluator
- Evaluate text
- Display results
- Access specific metrics
- Save reports

### compare_texts.py
Shows how to compare two texts side-by-side. Demonstrates:
- Comparing original vs revised text
- Analyzing differences in readability, sentiment, and bias
- Understanding how changes affect metrics

### batch_evaluation.py
Demonstrates evaluating multiple texts at once. Shows:
- Batch processing
- Comparing results across different text types
- Identifying patterns across multiple texts

### ai_content_evaluation.py
Example of evaluating AI-generated content. Demonstrates:
- Evaluating with context (prompts)
- Quality assessment for professional communication
- Generating recommendations
- Content safety checks

## Command-Line Usage

You can also use Text Eval from the command line:

```bash
# Evaluate text directly
python -m text_eval "Your text here"

# Evaluate text from a file
python -m text_eval --file sample.txt

# Save output to JSON
python -m text_eval --file sample.txt --output report.json --format json

# Disable specific metrics
python -m text_eval "Text" --no-bias --no-sentiment
```

## Creating Your Own Examples

Feel free to create your own examples based on these templates. The general pattern is:

1. Import TextEvaluator
2. Initialize with desired metrics
3. Evaluate your text(s)
4. Process and display results

For more information, see the main README.md in the project root.
