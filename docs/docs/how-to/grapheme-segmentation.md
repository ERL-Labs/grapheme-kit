# Grapheme Segmentation

This guide covers practical patterns for segmenting text using `Graphemizer`.

## Segment a Single String

The most basic use case is passing a string to `Graphemizer` and accessing the `.graphemes` property to get a list of the visual clusters.

```python
from grapheme_kit import Graphemizer

g = Graphemizer("নমস্কার")
print(g.graphemes)
# Output: ['ন', 'ম', 'স্', 'কা', 'র']
```

## Count Graphemes Accurately

When checking the length of an Indic text string, the built-in `len()` function will often return an inflated number because it counts code points. You can pass the `Graphemizer` object directly to `len()` for an accurate count.

```python
from grapheme_kit import Graphemizer

text = "नमस्ते"

print(len(text))
# Output: 6 (Inaccurate visual count)

g = Graphemizer(text)
print(len(g))
# Output: 4 (Accurate visual count)
```

## Iterate Over Graphemes

The `Graphemizer` instance acts as an iterator. You can easily loop through the graphemes using a standard `for` loop.

```python
from grapheme_kit import Graphemizer

g = Graphemizer("සිංහල")

for char in g:
    print(char)

# Output:
# සිං
# හ
# ල
```

## Handle Mixed-Script Text

`Graphemizer` is robust enough to handle strings containing multiple scripts seamlessly. Punctuation, spaces, and English characters are passed through correctly without breaking the Indic segmentation logic.

```python
from grapheme_kit import Graphemizer

text = "Hello നമസ്കാരം, world!"
g = Graphemizer(text)

print(g.graphemes)
# Output: ['H', 'e', 'l', 'l', 'o', ' ', 'ന', 'മ', 'സ്', 'കാ', 'രം', ',', ' ', 'w', 'o', 'r', 'l', 'd', '!']
```

## Batch Process Multiple Strings

If you have a list of sentences (e.g., from a dataset), you can use a list comprehension to process them all.

```python
from grapheme_kit import Graphemizer

corpus = [
    "வணக்கம்",
    "नमस्ते",
    "مَرْحَبًا"
]

segmented_corpus = [Graphemizer(sentence).graphemes for sentence in corpus]

print(segmented_corpus)
# Output: [['வ', 'ண', 'க்', 'க', 'ம்'], ['न', 'म', 'स्', 'ते'], ['مَ', 'رْ', 'حَ', 'بً', 'ا']]
```

!!! tip "Performance Tip"
    Instantiating `Graphemizer` multiple times in a tight loop is generally fast enough for most workloads. However, if you are processing massive datasets with millions of lines, you might want to instantiate the underlying `Normalizer` and `GraphemeSplitter` classes manually to avoid object creation overhead. Note that these are internal utility classes, so their APIs may change in future versions.
