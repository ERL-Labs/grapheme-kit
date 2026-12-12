# Add a Language or Script

New language support should reuse the shared core and add only the data or rules that are specific to the writing system.

## 1. Define a Script Profile

`BaseScriptProfile` stores the script-specific data used by the shared composer/decomposer logic.

```python
from grapheme_kit.core import BaseScriptProfile

profile = BaseScriptProfile(
    name="my_script",
    unicode_ranges=[(..., ...)],
    consonants=[...],
    vowels=[...],
    dependent_vowel_signs=[...],
    virama="...",
    inherent_vowel="...",
)
```

## 2. Reuse the Shared Components

If the common behavior is enough, assemble the processor directly from the existing implementations:

```python
from grapheme_kit.core import (
    BaseScriptProcessor,
    IndicComposer,
    IndicDecomposer,
    UnicodeNormalizer,
    UnicodeSegmenter,
)

processor = BaseScriptProcessor(
    profile=profile,
    normalizer=UnicodeNormalizer(),
    segmenter=UnicodeSegmenter(),
    composer=IndicComposer(profile),
    decomposer=IndicDecomposer(profile),
)
```

## 3. Register the Processor

```python
from grapheme_kit.core import registry

registry.register(processor, aliases=["my_alias"])
```

For explicit segmentation through that registered processor:

```python
from grapheme_kit import Graphemizer

g = Graphemizer("text", script="my_script")
print(g.graphemes)
```

## 4. Add a Custom Rule Only When Needed

If a script has an edge case that the shared implementation does not handle, extend only that component.

For example, a custom decomposer can inherit from `IndicDecomposer` and override the smallest method needed for the script-specific case. The normalizer, segmenter, and composer can still reuse the common implementations.

The same principle applies to every component: **keep common behavior in the shared classes and add script-specific code only where it contributes something new.**

## 5. Test the Extension

Add focused tests for:

- script detection / Unicode range handling,
- grapheme segmentation,
- compose/decompose behavior,
- script-specific edge cases.

Existing behavior for other scripts should remain unchanged.
