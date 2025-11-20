# pepino

A short description of the project

[![PyPI](https://img.shields.io/pypi/v/pepino.svg)](https://pypi.org/project/pepino/)
[![Python Version](https://img.shields.io/pypi/pyversions/pepino)](https://pypi.org/project/pepino/)
[![License](https://img.shields.io/pypi/l/pepino)](https://github.com/benjaminhallouin/pepino/blob/main/LICENSE)
[![codecov](https://codecov.io/gh/benjaminhallouin/pepino/branch/main/graph/badge.svg)](https://codecov.io/gh/benjaminhallouin/pepino)
[![Tests](https://github.com/benjaminhallouin/pepino/workflows/CI/badge.svg)](https://github.com/benjaminhallouin/pepino/actions?query=workflow%3ACI)
[![Documentation Status](https://readthedocs.org/projects/pepino/badge/?version=latest)](https://benjaminhallouin.github.io/pepino/)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Checked with mypy](https://www.mypy-lang.org/static/mypy_badge.svg)](https://mypy-lang.org/)
[![security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)

Welcome to the documentation for **pepino**!

## Features

- ✨ Modern Python package structure (src-layout)
- 🚀 Built with the latest Python standards (PEP 621, PEP 517)
- 🔒 Ultra-strict code quality (Ruff, MyPy, pre-commit)
- 🧪 Comprehensive testing with pytest
- 📚 Beautiful documentation with Material for MkDocs
- 🔄 Automated CI/CD with GitHub Actions
- 🔐 Security scanning (Bandit, Safety)
- 📦 Ready for PyPI distribution

## Quick Start

### Installation

Install from PyPI:

```bash
pip install pepino
```

For development:

```bash
git clone https://github.com/benjaminhallouin/pepino.git
cd pepino
pip install -e ".[dev]"
```

### Usage

```python
import pepino

# Your code here
```

## Development

### Setup Development Environment

```bash
# Install development dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install --install-hooks
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test file
pytest tests/test_version.py
```

### Code Quality

This project uses ultra-strict code quality tools:

- **Ruff**: Lightning-fast linting and formatting
- **MyPy**: Static type checking with strict mode
- **Bandit**: Security vulnerability scanning
- **Pre-commit**: Automated checks before each commit

```bash
# Run all pre-commit hooks
pre-commit run --all-files

# Run specific tools
ruff check .
mypy src/
bandit -r src/
```

## Contributing

Contributions are welcome! Please read our [Contributing Guidelines](https://github.com/benjaminhallouin/pepino/blob/main/CONTRIBUTING.md) before submitting a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/benjaminhallouin/pepino/blob/main/LICENSE) file for details.

## Links

- **Documentation**: [https://benjaminhallouin.github.io/pepino/](https://benjaminhallouin.github.io/pepino/)
- **PyPI**: [https://pypi.org/project/pepino/](https://pypi.org/project/pepino/)
- **Source Code**: [https://github.com/benjaminhallouin/pepino](https://github.com/benjaminhallouin/pepino)
- **Issue Tracker**: [https://github.com/benjaminhallouin/pepino/issues](https://github.com/benjaminhallouin/pepino/issues)
