# Quick Start

This guide gives you a fast, hands-on experience with every major feature in `grapheme-kit` under 5 minutes.

## 1. Evaluate with Metrics

Calculate NLP evaluation metrics scaled to grapheme boundaries. This ensures that a single missed modifier doesn't unfairly penalize the model as multiple code point errors. `grapheme-kit` provides `GraphemeCHRF` (chrF/chrF++), `CER`, and `charbleu`.

```python
from grapheme_kit.metric import GraphemeCHRF, CER, charbleu

hypothesis = "नमस्ते दुनिया"
reference = "नमस्ते दुनिया"

# GraphemeCHRF Corpus Score (chrF)
metric = GraphemeCHRF()
score = metric.corpus_score([hypothesis], [[reference]])
print(score.score)
# Output: 100.0

# Character Error Rate (CER)
error_rate = CER("كِتَابٌ", "كِتَابَ")
print(error_rate)
# Output: 0.25 (1 error / 4 total graphemes)

# CharBLEU
cb_score = charbleu("Xin chào các bạn", "Xin chào bạn")
print(cb_score)
# Output: 0.6554048980842736
```

## 2. Compute Distance

Compute the edit distance (Levenshtein), Hamming distance, Damerau-Levenshtein, Jaro, Jaro-Winkler, and Longest Common Subsequence between two strings using grapheme-aware calculations.

```python
from grapheme_kit import levenshtein, hamming
from grapheme_kit.distance import damerau_levenshtein, jaro, jaro_winkler, longest_common_subsequence

# "ஸ்ரீ" is 1 grapheme. "ஸ்ரி" is 2 graphemes.
# Therefore, the Levenshtein distance is 2.
print(levenshtein("ஸ்ரீ", "ஸ்ரி"))
# Output: 2

print(hamming("රැ", "රැහ"))
# Output: 1

print(damerau_levenshtein("weird", "wierd"))
# Output: 1

print(jaro("MARTHA", "MARHTA"))
# Output: 0.9444444444444445

print(longest_common_subsequence("GATTACA", "GCATCAG"))
# Output: 5
```

## 3. Segment Text

Use `Graphemizer` to split text into visual grapheme clusters correctly.

```python
from grapheme_kit import Graphemizer

text = "สวัสดี"
g = Graphemizer(text)

print(g.graphemes)
# Output: ['ส', 'วั', 'ส', 'ดี']

print(len(g))
# Output: 4

for grapheme in g:
    print(grapheme)
# Output:
# ส
# วั
# ส
# ดี
```

## 4. Decompose & Compose Phonetics

Break down complex clusters into their phonetic base consonants and vowels, and compose them back seamlessly.

```python
from grapheme_kit import decompose, compose

# Decomposing a Kannada word with a conjunct
decomposed = decompose("ನಮಸ್ಕಾರ")
print(decomposed)
# Output: ನ್ಅಮ್ಅಸ್ಕ್ಆರ್ಅ

# Composing it back to the original form
composed = compose(decomposed)
print(composed)
# Output: ನಮಸ್ಕಾರ
```

## Next Steps

- Want a deeper understanding of the theory? Check out the [Tutorials](../tutorials/introduction.md) series.
- Looking for practical application patterns? Read the [How-To Guides](../how-to/nlp-evaluation.md).
- Need comprehensive details? Dive into the [API Reference](../reference/metrics.md).
