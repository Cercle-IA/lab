# Contributing to Text Eval

Thank you for considering contributing to Text Eval! This document provides guidelines and instructions for contributing.

## Code of Conduct

Be respectful and inclusive. We're building tools for responsible AI use, and that starts with how we work together.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (Python version, OS, etc.)

### Suggesting Features

1. Open an issue describing:
   - The feature and its use case
   - How it aligns with the project goals
   - Potential implementation approach

### Submitting Code

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes following our coding standards
4. Add tests for new functionality
5. Ensure all tests pass: `pytest tests/`
6. Format code: `black src/ tests/`
7. Commit with clear messages
8. Push to your fork
9. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/text-eval.git
cd text-eval

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

## Coding Standards

- Follow PEP 8 style guide
- Use type hints where appropriate
- Write docstrings for all public functions and classes
- Keep functions focused and modular
- Add comments for complex logic

## Testing

- Write tests for all new features
- Maintain test coverage above 80%
- Test edge cases and error conditions
- Run the full test suite before submitting:

```bash
pytest tests/ -v
pytest tests/ --cov=text_eval --cov-report=html
```

## Documentation

- Update README.md for new features
- Add examples for new functionality
- Update docstrings
- Keep documentation clear and concise

## Commit Messages

- Use clear, descriptive commit messages
- Start with a verb in present tense (Add, Fix, Update, etc.)
- Reference issues when relevant: "Fix #123: Description"

Good examples:
- `Add support for custom word lists in bias detection`
- `Fix coherence score calculation for single-sentence texts`
- `Update documentation for batch evaluation`

## Pull Request Process

1. Update the README.md with details of significant changes
2. Add or update tests as needed
3. Ensure all tests pass
4. Update documentation
5. Request review from maintainers
6. Address review feedback

## Questions?

Feel free to open an issue for questions or discussions about contributing.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
