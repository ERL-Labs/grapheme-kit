"""Malayalam normalizer, segmenter, composer, decomposer, and processor."""

from __future__ import annotations

import grapheme
from grapheme_kit.core.composer import IndicComposer
from grapheme_kit.core.decomposer import IndicDecomposer
from grapheme_kit.core.normalizer import UnicodeNormalizer
from grapheme_kit.core.processor import BaseScriptProcessor
from grapheme_kit.core.segmenter import RuleBasedSegmenter
from grapheme_kit.scripts.malayalam.profile import MalayalamProfile


class MalayalamNormalizer(UnicodeNormalizer):
    """Handles Malayalam Unicode NFC normalization and legacy chillu sequences.

    Before Unicode 5.1 chillus were written as consonant + chandrakkala + ZWJ; implementations
    "must be prepared to handle both" (Unicode Core Spec ch. 12, "Legacy Chillu Sequences",
    Table 12-43). They are mapped to the atomic chillu letters (U+0D7A-U+0D7E) so that a
    stripped ZWJ can never turn a chillu into a consonant with a visible chandrakkala.
    """

    LEGACY_CHILLUS = {
        "ണ്‍": "ൺ",  # ണ്‍ -> ൺ
        "ന്‍": "ൻ",  # ന്‍ -> ൻ
        "ര്‍": "ർ",  # ര്‍ -> ർ
        "ല്‍": "ൽ",  # ല്‍ -> ൽ
        "ള്‍": "ൾ",  # ള്‍ -> ൾ
    }

    def normalize(self, text: str) -> str:
        text = super().normalize(text)
        for legacy, chillu in self.LEGACY_CHILLUS.items():
            text = text.replace(legacy, chillu)
        return text


class MalayalamSegmenter(RuleBasedSegmenter):
    """Malayalam grapheme segmenter."""
    pass


class MalayalamComposer(IndicComposer):
    """Malayalam grapheme composer combining chandrakkala consonants and vowels."""

    def __init__(self, profile: MalayalamProfile | None = None) -> None:
        super().__init__(profile=profile or MalayalamProfile())


class MalayalamDecomposer(IndicDecomposer):
    """Malayalam phonetic decomposer splitting syllables into consonant + virama + vowel."""

    def __init__(self, profile: MalayalamProfile | None = None) -> None:
        super().__init__(profile=profile or MalayalamProfile())


class MalayalamProcessor(BaseScriptProcessor):
    """Complete Malayalam script processor."""

    def __init__(self) -> None:
        profile = MalayalamProfile()
        super().__init__(
            profile=profile,
            normalizer=MalayalamNormalizer(),
            segmenter=MalayalamSegmenter(),
            composer=MalayalamComposer(profile=profile),
            decomposer=MalayalamDecomposer(profile=profile),
        )
