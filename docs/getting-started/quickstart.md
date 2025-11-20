# Quick Start

This guide will help you get started with pepino.

## Basic Usage

```python
import pepino

# Check version
print(pepino.__version__)
```

## Examples

### Example 1: Basic Usage

```python
from pepino import exceptions

try:
    # Your code here
    pass
except exceptions.PepinoError as e:
    print(f"Error: {e}")
```

## Next Steps

- Read the [API Reference](../reference/index.md) for detailed documentation
- Check out the [Contributing Guidelines](../development/contributing.md) to contribute
- Report issues on [GitHub](https://github.com/benjaminhallouin/pepino/issues)
