# <span class="gk-wordmark">grapheme<span class="gk-kit">-kit</span></span>

[![PyPI version](https://img.shields.io/pypi/v/grapheme-kit.svg)](https://pypi.org/project/grapheme-kit/)

```bash
pip install grapheme-kit
```

Every character-level NLP metric — chrF, CER, edit distance — silently assumes that one Unicode code point is one visually perceived character. That assumption often holds for simple text representations, but it breaks down whenever a single visual unit (a **grapheme cluster**) is built from several code points.

`grapheme-kit` redefines these metrics at the **grapheme** level instead of the code-point level. It doesn't replace chrF, chrF++, or CER — it complements them: the standard metrics give you the code-point-local view, `grapheme-kit` gives you the linguistic-unit view. For scripts where the two coincide, the numbers agree. For scripts where they diverge, `grapheme-kit` is the one that matches what a human actually reads.

For example, standard Python sees the Tamil word "Shri" (`ஸ்ரீ`) as 4 separate code points. Visually, and linguistically, it is a single cluster. `grapheme-kit` treats it as 1 grapheme — and scores it that way everywhere: segmentation, distance, and evaluation metrics alike.

Try out the library directly in your browser at the [Grapheme-Kit Live Demo](https://grapheme-kit.pages.dev/){:target="_blank"}.

## Key Features

- **Grapheme-Aware Evaluation Metrics**: chrF, chrF++, Character Error Rate (`CER`), and CharBLEU, redefined at the grapheme boundary instead of the code-point boundary — usable on any language, most impactful on complex scripts.
- **Grapheme-Aware Distance**: Levenshtein, Damerau-Levenshtein, Hamming, Jaro, Jaro-Winkler, and Longest Common Subsequence, all computed over grapheme clusters instead of code points.
- **Accurate Segmentation**: resolves Unicode grapheme clusters and allows script-specific rules for conjuncts and other special sequences.
- **Phonetic Canonicalization**: compose and decompose graphemes for languages with registered script-specific phonetic rules (Hindi, Marathi, Nepali, Sanskrit, Kannada, Malayalam, Tamil, Sinhala).
- **Two Interfaces**: a Python API and a `gkit` command-line tool, so the same grapheme-aware numbers are available whether you're scripting, exploring in a notebook, or piping text on the command line.

## Quick Example

```python
from grapheme_kit.metric import CER

# A speech-recognition system drops one vowel marker from "namaste".
reference  = "नमस्ते"
hypothesis = "नमस्त"

# Code-point CER treats this as a 6-character string with 1 deletion.
# Grapheme CER correctly sees 4 visual units with 1 wrong -- the real error rate.
print(CER(hypothesis, reference))
# Output: 0.25
```

## Why grapheme-kit?

The problem isn't Tamil or Sinhala specifically — it's that code points and visually-perceived characters silently diverge for some scripts and not others. A metric defined on code points is only ever *accidentally* correct.

| | Code-point metrics (standard chrF / CER) | `grapheme-kit` |
| --- | --- | --- |
| **English, German, and other scripts where code point = grapheme** | Correct | Identical result — no regression |
| **Scripts where one grapheme spans several code points** | Can miscount the error rate | Scores the grapheme unit rather than the individual encoding units |
| **Segmentation** | Splits on code points | Splits on grapheme clusters, with script-specific rules where needed |
| **Phonetic decomposition** | Not applicable | Available for languages with registered composition/decomposition rules |
| **Interfaces** | — | Python API and `gkit` command-line tool |

## Documentation Map

- **[NLP Evaluation](how-to/nlp-evaluation.md)** and **[Measuring Quality](tutorials/metrics.md)**: the grapheme-aware metrics that are the core of this library.
- **[System Architecture](explanation/system-architecture.md)**: how a segmentation request, a metric request, and a distance request all flow through one common grapheme interface.
- **[Installation](getting-started/installation.md)** and **[Quick Start](getting-started/quickstart.md)**: get running in a few minutes.
- **[Tutorials](tutorials/introduction.md)**: a guided walkthrough from the code-point/grapheme distinction through segmentation and decomposition.
- **[How-To Guides](how-to/nlp-evaluation.md)**: task-focused recipes, including the [command line](how-to/cli-usage.md).
- **[API Reference](reference/metrics.md)**: complete coverage of every module and class.
- **[Explanation](explanation/evaluation-metrics.md)**: the mathematical and linguistic reasoning behind grapheme-aware metrics and script-specific processing.

![Python Version](https://img.shields.io/badge/python-%3E%3D3.10-green)
![License](https://img.shields.io/badge/license-MIT-green)
