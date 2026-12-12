# Installation

## Prerequisites

- **Python**: Version 3.10 or newer.
- **uv**: We recommend using the `uv` package manager for fast and reliable dependency resolution. (See [uv documentation](https://docs.astral.sh/uv/)).

## Install from PyPI

```bash
pip install grapheme-kit
```

This installs the Python package and the `grapheme-kit` / `gkit` command-line executables.

## Install from Source

If you want to install directly from the repository:

```bash
git clone https://github.com/ERL-Labs/grapheme-kit.git
cd grapheme-kit
uv sync
```

## Verify Installation

Open a Python shell and try importing the library:

```python
from grapheme_kit import Graphemizer

g = Graphemizer("किताब")
print(g.graphemes)
# Output: ['कि', 'ता', 'ब']
```

If you see the output above without any errors, the installation was successful.

### Verify the CLI

You can also verify that the command-line interface was successfully installed and is available in your environment:

```bash
gkit --help
```

Or using the long alias:

```bash
grapheme-kit --help
```

Both commands should print the help text detailing the available subcommands and options.

## Dependencies

When you install `grapheme-kit`, the following core dependencies are automatically installed:

- `grapheme` (≥0.6.0): Used as the base Unicode grapheme cluster foundation.
- `textdistance` (≥4.6.3): Used to compute Levenshtein and Hamming distances.
- `sacrebleu` (≥2.6.0): The base library extended for `GraphemeCHRF`.
