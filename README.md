# Pepino

A professional timesheet generator for creating beautiful PDF activity reports (CRA).

## Features

- 📅 **Automatic Calendar Generation**: Creates monthly calendars with working days tracking
- 🎨 **Professional Design**: Clean, corporate-style PDFs with customizable logos
- 🇫🇷 **French Holidays**: Automatic detection of French public holidays
- ✍️ **Digital Signatures**: Support for digital signature images
- 📊 **Summary Statistics**: Automatic calculation of working days vs absence days
- 🎯 **Easy to Use**: Simple CLI and Python API

## Installation

```bash
pip install pepino
```

## Quick Start

### Command Line

Generate a timesheet for December 2024:

```bash
pepino timesheet -m 12 -y 2024
```

With absence days:

```bash
pepino timesheet -m 12 -y 2024 -abs 2024-12-24 2024-12-31
```

Full options:

```bash
pepino timesheet \
  -m 12 \
  -y 2024 \
  -abs 2024-12-24 2024-12-31 \
  --consultant "John Doe" \
  --manager "Jane Smith" \
  --assets ./my-assets \
  -o "December_2024_Timesheet.pdf"
```

### Python API

```python
from pepino import generate_timesheet_pdf

# Basic usage
generate_timesheet_pdf(
    month=12,
    year=2024,
)

# With custom parameters
generate_timesheet_pdf(
    month=12,
    year=2024,
    absence_days=["2024-12-24", "2024-12-31"],
    consultant_name="John Doe",
    manager_name="Jane Smith",
    output_file="my_timesheet.pdf",
)
```

## Assets

To use custom logos and signatures, create an `assets` directory with:

- `littlebigconnection.png` - Company logo 1
- `allianztrade.png` - Company logo 2
- `signature.png` - Consultant's signature

## Development

### Setup

```bash
# Clone the repository
git clone https://github.com/benjaminhallouin/pepino.git
cd pepino

# Install with development dependencies
pip install -e ".[dev,test]"

# Install pre-commit hooks
pre-commit install
```

### Running Tests

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=pepino --cov-report=html

# Run specific tests
pytest tests/test_timesheet.py
```

### Code Quality

This project maintains extremely high code quality standards:

- ✅ **Ruff**: Ultra-fast linting and formatting (ALL rules enabled)
- ✅ **MyPy**: Strict static type checking
- ✅ **Pre-commit**: Automatic code quality checks
- ✅ **100% Type Coverage**: All code is fully typed
- ✅ **Google Docstrings**: Comprehensive documentation

```bash
# Run linting
ruff check .

# Run formatting
ruff format .

# Run type checking
mypy src/
```

## Documentation

Full documentation is available at: https://benjaminhallouin.github.io/pepino

## License

MIT License - see [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Author

Benjamin Hallouin - benjamin.hallouin@gmail.com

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

---

## ✨ Features

- 🚀 **Modern Python Package**: Built with latest standards (PEP 621, PEP 517, src-layout)
- 🔒 **Ultra-Strict Quality**: Ruff, MyPy (strict mode), Bandit, Safety checks
- 🧪 **Comprehensive Testing**: pytest with coverage, parallel execution, hypothesis
- 📚 **Beautiful Docs**: Material for MkDocs with automatic API documentation
- 🔄 **Full CI/CD**: Multi-platform testing, security scans, automated releases
- 🎯 **Type Safety**: 100% type hints with strict MyPy configuration
- 🛡️ **Security First**: Automated vulnerability scanning and secret detection
- 📦 **Distribution Ready**: Configured for PyPI publishing

## 📦 Installation

```bash
pip install pepino
```

### Development Installation

```bash
git clone https://github.com/benjaminhallouin/pepino.git
cd pepino
pip install -e ".[dev,test,docs]"
pre-commit install
```

## 🚀 Quick Start

```python
import pepino

# Check version
print(pepino.__version__)

# Your code here
```

## 🛠️ Development

### Prerequisites

- Python 3.10+
- Git
- Pre-commit

### Setup Development Environment

```bash
# Install development dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install --install-hooks

# Run tests
pytest

# Run all quality checks
pre-commit run --all-files
```

### Code Quality Standards

This project maintains **world-class** code quality standards:

#### Linting & Formatting

- **Ruff**: Ultra-fast linter and formatter (replaces flake8, isort, black)
- Enforces 600+ rules including:
  - PEP 8 compliance
  - Import sorting
  - Type annotations
  - Security best practices
  - Code complexity limits

#### Type Checking

- **MyPy**: Strict static type checking
- 100% type coverage required
- No `Any` types without justification
- Strict function signatures

#### Security

- **Bandit**: Security vulnerability scanner
- **Safety**: Dependency vulnerability checker
- **TruffleHog**: Secret detection
- **detect-secrets**: Pre-commit secret detection

#### Testing

- **pytest**: Test framework
- Minimum 90% code coverage
- Parallel test execution
- Property-based testing with Hypothesis

### Running Quality Checks

```bash
# Linting
ruff check .
ruff format .

# Type checking
mypy src/

# Security
bandit -r src/
safety check

# Tests with coverage
pytest --cov --cov-report=html

# All checks (runs in CI)
pre-commit run --all-files
```

### Documentation

```bash
# Serve documentation locally
mkdocs serve

# Build documentation
mkdocs build

# Deploy to GitHub Pages
mkdocs gh-deploy
```

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md) first.

### Contribution Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and quality checks
5. Commit with conventional commits (`feat:`, `fix:`, `docs:`, etc.)
6. Push to your fork
7. Open a Pull Request

### Commit Message Format

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add new validation feature
fix: resolve issue with configuration loading
docs: update installation instructions
test: add tests for edge cases
ci: update GitHub Actions workflow
```

## 📋 Project Structure

```
pepino/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml              # Continuous Integration
│   │   └── release.yml          # Release automation
│   └── dependabot.yml           # Dependency updates
├── docs/                        # Documentation
│   ├── getting-started/
│   ├── development/
│   └── about/
├── src/
│   └── pepino/
│       ├── __init__.py
│       ├── exceptions.py
│       ├── types.py
│       ├── tests/                       # Test suite
│   ├── conftest.py
│   ├── test_version.py
│   └── test_exceptions.py
├── .pre-commit-config.yaml      # Pre-commit hooks
├── pyproject.toml               # Project configuration
├── mkdocs.yml                   # Documentation config
├── LICENSE
└── README.md
```

## 🔧 Configuration Files

- **pyproject.toml**: PEP 621 compliant project configuration
- **.pre-commit-config.yaml**: 15+ pre-commit hooks for code quality
- **mkdocs.yml**: Documentation configuration with Material theme
- **.github/workflows/**: Complete CI/CD pipeline

## 📊 GitHub Actions Workflows

### CI Pipeline

- ✅ Pre-commit checks
- ✅ Linting (Ruff)
- ✅ Type checking (MyPy)
- ✅ Security scanning (Bandit, Safety, TruffleHog)
- ✅ Tests on Python 3.10, 3.11, 3.12, 3.13
- ✅ Tests on Ubuntu, Windows, macOS
- ✅ Code coverage reporting
- ✅ Documentation build
- ✅ Package build verification

### Release Pipeline

- 📦 Automated PyPI publishing
- 📝 GitHub Release creation
- 📚 Documentation deployment
- 🏷️ Semantic versioning

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- **Documentation**: [https://benjaminhallouin.github.io/pepino/](https://benjaminhallouin.github.io/pepino/)
- **PyPI**: [https://pypi.org/project/pepino/](https://pypi.org/project/pepino/)
- **Source Code**: [https://github.com/benjaminhallouin/pepino](https://github.com/benjaminhallouin/pepino)
- **Issue Tracker**: [https://github.com/benjaminhallouin/pepino/issues](https://github.com/benjaminhallouin/pepino/issues)
- **Changelog**: [CHANGELOG.md](CHANGELOG.md)

## 🙏 Acknowledgments

This project structure is inspired by best practices from the Python community and follows recommendations from:

- [PyPA](https://www.pypa.io/)
- [Python Packaging Guide](https://packaging.python.org/)
- [Hypermodern Python](https://cjolowicz.github.io/posts/hypermodern-python-01-setup/)

## 💬 Support

- 📫 Email: benjamin.hallouin@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/benjaminhallouin/pepino/issues)
- 💡 Discussions: [GitHub Discussions](https://github.com/benjaminhallouin/pepino/discussions)

---

Made with ❤️ by Benjamin Hallouin
