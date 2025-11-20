# Installation

## From PyPI

The simplest way to install pepino is from PyPI:

```bash
pip install pepino
```

## From Source

To install the latest development version from source:

```bash
git clone https://github.com/benjaminhallouin/pepino.git
cd pepino
pip install -e .
```

## Development Installation

For development work, install with all dependencies:

```bash
pip install -e ".[dev,test,docs]"
```

### Prerequisites

- Python 3.10+
- pip 23.0+

## Virtual Environment

It's recommended to use a virtual environment:

=== "venv"

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    pip install pepino
    ```

=== "conda"

    ```bash
    conda create -n pepino python=3.14
    conda activate pepino
    pip install pepino
    ```

=== "uv"

    ```bash
    uv venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    uv pip install pepino
    ```
