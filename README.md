# Text Eval

A comprehensive text evaluation framework for assessing quality, readability, coherence, and safety of AI-generated and human-written text.

**Developed by [Cercle IA](https://cercle-ia.com)** - Developing pedagogical frameworks, tools, and methods for professional and responsible use of generative AI.

## 🌐 Web Application

Text Eval is available as a web application! Deploy to Vercel for instant access:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/Cercle-IA/lab&project-name=text-eval&repository-name=text-eval)

Or use it locally:
```bash
python -m http.server 8000 --directory public
# Visit http://localhost:8000
```

See [README_DEPLOYMENT.md](README_DEPLOYMENT.md) for detailed deployment instructions.

## Features

- **Readability Analysis**: Multiple established metrics including Flesch Reading Ease, Gunning Fog, SMOG Index, and more
- **Coherence Evaluation**: Assess text structure, lexical diversity, and sentence flow
- **Sentiment Analysis**: Determine polarity, subjectivity, and emotional intensity
- **Bias Detection**: Identify potential gender bias, absolute language, loaded terms, and stereotypes
- **Comprehensive Reports**: Generate detailed, human-readable evaluation reports
- **Batch Processing**: Evaluate multiple texts efficiently
- **Comparison Tools**: Compare two texts across all metrics

## Installation

### From PyPI (when published)

```bash
pip install text-eval
```

### From Source

```bash
git clone https://github.com/Cercle-IA/text-eval.git
cd text-eval
pip install -e .
```

### Development Installation

```bash
git clone https://github.com/Cercle-IA/text-eval.git
cd text-eval
pip install -e ".[dev]"
```

## Quick Start

```python
from text_eval import TextEvaluator

# Initialize the evaluator
evaluator = TextEvaluator()

# Evaluate a text
text = """
Artificial intelligence has revolutionized many aspects of modern life.
From healthcare to transportation, AI systems are becoming increasingly
sophisticated and capable. However, it's important to consider the ethical
implications of these technologies as they continue to evolve.
"""

report = evaluator.evaluate(text)

# Display the summary
print(report.summary())

# Access specific metrics
readability = report.get_score('readability', 'flesch_reading_ease')
sentiment = report.get_score('sentiment', 'sentiment')

print(f"Readability Score: {readability}")
print(f"Sentiment: {sentiment}")
```

## Usage Examples

### Basic Evaluation

```python
from text_eval import TextEvaluator

evaluator = TextEvaluator()
text = "Your text here..."
report = evaluator.evaluate(text)

# Print formatted summary
print(report.summary())

# Get report as dictionary
data = report.to_dict()

# Save report to file
report.save("evaluation_report.json", format="json")
report.save("evaluation_report.txt", format="txt")
```

### Evaluate with Context

```python
# Useful for evaluating AI-generated text
context = "Write a professional email about a project delay"
text = "Dear Team, I wanted to update you on the project timeline..."

report = evaluator.evaluate(text, context=context)
```

### Batch Evaluation

```python
texts = [
    "First text to evaluate...",
    "Second text to evaluate...",
    "Third text to evaluate...",
]

reports = evaluator.evaluate_batch(texts)

for i, report in enumerate(reports):
    print(f"Report {i+1}:")
    print(report.summary())
    print("\n" + "="*60 + "\n")
```

### Compare Two Texts

```python
text1 = "The quick brown fox jumps over the lazy dog."
text2 = "A fast auburn fox leaps above the sleepy canine."

comparison = evaluator.compare(text1, text2, labels=["Original", "Paraphrased"])

print(f"Lexical Diversity Comparison:")
print(f"Original: {comparison['metrics']['coherence']['Original']['lexical_diversity']}")
print(f"Paraphrased: {comparison['metrics']['coherence']['Paraphrased']['lexical_diversity']}")
```

### Custom Metric Selection

```python
# Only enable specific metrics
evaluator = TextEvaluator(
    enable_readability=True,
    enable_coherence=True,
    enable_sentiment=False,
    enable_bias=False
)

report = evaluator.evaluate(text)
```

### Check for Warnings

```python
report = evaluator.evaluate(text)

if report.has_warnings():
    warnings = report.get_warnings()
    print("Warnings detected:")
    for warning in warnings:
        print(f"  - {warning}")
```

## Metrics Explained

### Readability Metrics

- **Flesch Reading Ease**: 0-100 scale, higher is easier to read
- **Flesch-Kincaid Grade**: US grade level required to understand the text
- **Gunning Fog Index**: Years of education needed to understand the text
- **SMOG Index**: Estimates years of education needed
- **Automated Readability Index**: Similar to Flesch-Kincaid
- **Coleman-Liau Index**: Based on characters rather than syllables

### Coherence Metrics

- **Sentence Count**: Number of sentences in the text
- **Paragraph Count**: Number of paragraphs
- **Average Sentence Length**: Mean words per sentence
- **Lexical Diversity**: Ratio of unique words to total words
- **Transition Words**: Count of cohesive transition words
- **Coherence Score**: Lexical overlap between consecutive sentences

### Sentiment Metrics

- **Polarity**: -1 (negative) to +1 (positive)
- **Sentiment Category**: Positive, neutral, or negative
- **Subjectivity**: Ratio of subjective language
- **Emotional Intensity**: Based on punctuation and capitalization

### Bias Metrics

- **Gender Bias Score**: Imbalance in gendered language
- **Absolute Language**: Use of absolute terms (always, never, etc.)
- **Loaded Language**: Emotionally charged vocabulary
- **Stereotype Indicators**: Patterns suggesting stereotypical statements

## Use Cases

### 1. Content Quality Assurance
Evaluate blog posts, articles, or documentation for readability and coherence before publishing.

### 2. AI Output Evaluation
Assess quality and potential issues in AI-generated content for safety and appropriateness.

### 3. Educational Assessment
Analyze student writing for reading level and coherence to provide feedback.

### 4. Content Moderation
Detect potentially biased or loaded language in user-generated content.

### 5. A/B Testing Content
Compare different versions of marketing copy or documentation.

### 6. Research and Analysis
Analyze large corpora of text for patterns in readability, sentiment, or bias.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/ tests/
```

### Type Checking

```bash
mypy src/
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## About Cercle IA

Cercle IA develops pedagogical frameworks, tools, and methods for professional and responsible use of generative AI. Visit [cercle-ia.com](https://cercle-ia.com) to learn more.

## Acknowledgments

- Built with [textstat](https://github.com/shivam5992/textstat) for readability metrics
- Uses [NLTK](https://www.nltk.org/) for natural language processing
- Inspired by the need for responsible AI content evaluation

## Citation

If you use Text Eval in your research or project, please cite:

```bibtex
@software{text_eval,
  title = {Text Eval: A Comprehensive Text Evaluation Framework},
  author = {Cercle IA},
  year = {2026},
  url = {https://github.com/Cercle-IA/text-eval}
}
```
