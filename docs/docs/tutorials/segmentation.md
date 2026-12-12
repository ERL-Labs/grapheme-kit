# Segmenting Text

This section walks you through your first grapheme segmentation using `grapheme-kit`.

## Your First Segmentation

Let's segment a simple Hindi word using the `Graphemizer` class.

```python
from grapheme_kit import Graphemizer

# "namaste" — hello in Hindi
g = Graphemizer("नमस्ते")

print(g.graphemes)
# Output: ['न', 'म', 'स्', 'ते']

print(f"Number of graphemes: {len(g)}")
# Output: Number of graphemes: 4
```

Notice how `स्` is kept together as a single unit rather than being split into `स` and the virama marker `्`. The `Graphemizer` correctly identifies this as one atomic visual cluster.

## Iterating Over Graphemes

The `Graphemizer` instance is directly iterable. You can loop through each grapheme just like a list:

```python
from grapheme_kit import Graphemizer

for grapheme in Graphemizer("नमस्ते"):
    print(grapheme)

# Output:
# न
# म
# स्
# ते
```

## Accurate Length Counting

Standard `len()` on an Indic string returns the number of code points, not the number of visual characters. Use `len(Graphemizer(...))` for an accurate count:

```python
text = "नमस्ते"

print(len(text))                # Output: 6  (code points — inaccurate)
print(len(Graphemizer(text)))   # Output: 4  (graphemes — accurate)
```

---

**Next:** [Understanding Conjuncts](conjuncts.md)
