# Add a Metric

All grapheme-aware metrics use one abstract base class: `BaseMetric`.

## 1. Inherit Directly from BaseMetric

```python
from grapheme_kit.core import BaseMetric
from grapheme_kit import Graphemizer


class GraphemeLengthDifference(BaseMetric):
    def compute(self, s1: str, s2: str) -> int:
        return abs(len(Graphemizer(s1)) - len(Graphemizer(s2)))
```

There is no need to add another abstract class only to categorize the metric as a distance, similarity, or evaluation metric.

## 2. Use the Metric

`BaseMetric` already provides the callable interface:

```python
metric = GraphemeLengthDifference()

print(metric.compute("first", "second"))
print(metric("first", "second"))
```

Both forms call the same `compute()` implementation.

## 3. Reuse the Common Grapheme Interface

If the metric works on text units, use `Graphemizer` rather than implementing separate segmentation logic inside the metric.

## 4. Add Tests

Test the metric's `compute()` method, callable form, and representative grapheme cases. If a functional wrapper is also exposed, verify that it matches the class implementation.
