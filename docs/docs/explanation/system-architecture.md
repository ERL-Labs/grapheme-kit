# System Architecture

This page describes the system-level architecture of `grapheme-kit`: the ways a user can interact with the library, and how each of those interactions is built on the same underlying grapheme engine.

## Core Grapheme Operations

Three core grapheme-aware operations share the same underlying grapheme interface:

1. **Graphemes** — segment raw text into grapheme clusters.
2. **A metric** — a grapheme-aware evaluation score (chrF, chrF++, CER, CharBLEU) between a hypothesis and a reference.
3. **A distance** — a grapheme-aware edit distance or similarity score (Levenshtein, Damerau-Levenshtein, Hamming, Jaro, Jaro-Winkler, Longest Common Subsequence) between two strings.

All three requests are entry points into the same system, and all three route through one common grapheme interface before producing output — a metric or a distance is never computed directly on raw text; it is always computed on the grapheme clusters that text decomposes into.

```mermaid
graph TD
    U([User]) -->|"1. segment"| G[Graphemizer]
    U -->|"2. score"| M["Metric functions
chrF / chrF++ / CER / CharBLEU"]
    U -->|"3. compare"| D["Distance functions
Levenshtein / Damerau-Levenshtein / Hamming / Jaro / Jaro-Winkler / LCS"]

    M --> GI[[Common Grapheme Interface]]
    D --> GI
    G --> GI

    GI --> O([Output])
```

Every branch — segmentation, metrics, distance — ultimately calls the same grapheme-splitting logic. A metric function doesn't reimplement segmentation; it calls the `Graphemizer`, gets grapheme clusters back, and computes its score over those clusters. This is why grapheme-aware behavior is consistent everywhere in the library: there is exactly one place that decides what counts as "one character."

## Two Interfaces, One Engine

The three interactions above are exposed through two interfaces:

- **Python API** — `import grapheme_kit` in a script, notebook, or larger pipeline.
- **Command Line** (`gkit`, alias for `grapheme-kit`) — the same operations (`graphemize`, `distance`, `evaluate`, `decompose`, `compose`, `normalize`), plus file/stdin input and JSON output, for use outside Python. See [Command Line Usage](../how-to/cli-usage.md).

Both interfaces are thin wrappers over the same engine — a Python API call and the equivalent CLI invocation always produce the same numbers.

## Internal Pipeline (Segmentation Detail)

Zooming into the Graphemizer step specifically: raw text passes through two internal stages before it becomes a grapheme list.

```mermaid
graph LR
    A(Raw Text) -->|Input| B[Normalizer]
    B -->|Unicode + script-specific normalization| C[GraphemeSplitter]
    C -->|Unicode + script-specific cluster rules| D(Grapheme List)
```

This internal detail matters if you're debugging segmentation behavior, but from the system-level view above, it's all folded into the single "Graphemizer" box that every other feature depends on.


## Extension Architecture

The extension model is intentionally small:

- `BaseNormalizer`, `BaseSegmenter`, `BaseComposer`, and `BaseDecomposer` define the main processing contracts.
- `IndicComposer` and `IndicDecomposer` provide shared composition/decomposition behavior for compatible script profiles.
- `BaseScriptProfile` stores script-specific data, while `BaseScriptProcessor` combines the processing components for registration.
- `BaseMetric` is the single metric abstraction. Concrete distance, similarity, and evaluation metrics inherit directly from it.

An extra abstraction should only exist when it adds shared behavior. Category-only metric layers are intentionally avoided.

For extension examples, see [Add a Language or Script](../how-to/add-language.md) and [Add a Metric](../how-to/add-metric.md).
