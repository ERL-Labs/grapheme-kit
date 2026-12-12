# Phonetic Decomposition

This section demonstrates how to break graphemes down to their phonetic building blocks and rebuild them.

## What is Decomposition?

Every Indic grapheme cluster is built from a **consonant** (the base shape) and a **vowel** (which determines how the consonant sounds). For example:

- `கா` = consonant `க` + vowel `ஆ`
- `கி` = consonant `க` + vowel `இ`

Decomposition splits a grapheme into these two parts, represented as:
- The consonant with a **hal/virama** marker (the silent consonant form)
- The **base independent vowel**

For example: `கா` decomposes into `க்` + `ஆ`.

## Decomposing Tamil Text

```python
from grapheme_kit import decompose

# "ka" with the "aa" vowel
print(decompose("கா"))
# Output: க்ஆ

# A full word — vowels are separated from their consonants
print(decompose("வணக்கம்"))
# Output: வ்அண்அக்க்அம்
```

## Decomposing Sinhala Text

```python
from grapheme_kit import decompose

print(decompose("සිංහල"))
# Output: ස්ඉංහ්අල්අ
```

## Other Languages

The same `decompose()` call works for Hindi, Marathi, Nepali, Sanskrit, Kannada and Malayalam; the script is detected automatically.

```python
from grapheme_kit import decompose

print(decompose("किताब"))
# Output: क्इत्आब्अ

print(decompose("നമസ്കാരം"))
# Output: ന്അമ്അസ്ക്ആര്അം
```

## Composing Back

Applying `compose()` to a decomposed string will reconstruct the original grapheme clusters.

```python
from grapheme_kit import decompose, compose

original = "किताब"
decomposed = decompose(original)
restored = compose(decomposed)

print(restored)           # Output: किताब
assert original == restored  # Always true
```

## Practical Use: Changing a Vowel

Decomposition is particularly useful when you want to programmatically change the vowel of a consonant.

```python
from grapheme_kit import decompose, compose

# Original: "kaa" (क + आ)
# Goal: change the vowel to "इ" to get "ki" (कि)

decomposed = decompose("का")
# decomposed is now "क्आ"

# Replace the vowel part manually
modified = "क्इ"

result = compose(modified)
print(result)
# Output: कि
```

## Summary

You have completed the tutorial series. Here is what you covered:

1. The difference between code points and graphemes, and why it matters for evaluation.
2. Why grapheme-aware metrics complement -- rather than replace -- chrF, chrF++, CER, and CharBLEU, and produce identical results for scripts where code points and graphemes already coincide.
3. How the `Graphemizer` pipeline works internally.
4. How to segment Tamil conjuncts and Sinhala ZWJ sequences correctly.
5. How to decompose and compose graphemes for phonetic manipulation.

**Continue to:** [NLP Evaluation](../how-to/nlp-evaluation.md) for practical task-specific recipes.
