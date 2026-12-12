"""Sinhala grapheme composer for recombining decomposed phonetic units."""

from __future__ import annotations

import grapheme
from grapheme_kit.core.composer import IndicComposer
from grapheme_kit.scripts.sinhala.decomposer import SinhalaDecomposer
from grapheme_kit.scripts.sinhala.profile import SinhalaProfile


class SinhalaComposer(IndicComposer):
    """Sinhala grapheme composer combining hal akuru and vowels."""

    SINHALA_VOWELS = [
        "අ", "ආ", "ඇ", "ඈ", "ඉ", "ඊ", "උ", "ඌ",
        "ඍ", "ඎ", "එ", "ඒ", "ඓ", "ඔ", "ඕ", "ඖ",
        "අං", "අඃ",
    ]

    SINHALA_ACCENT_SYMBOLS = [
        "", "ා", "ැ", "ෑ", "ි", "ී", "ු", "ූ", "ෘ",
        "ෲ", "ෙ", "ේ", "ෛ", "ො", "ෝ", "ෞ",
        "ං", "ඃ",
    ]

    ZWJ_CHARS = [
        "ක්ව්", "ක්ෂ්", "ග්ධ්", "ට්ඨ්", "ත්ව්", "ත්ථ්",
        "ද්ධ්", "න්ථ්", "න්ද්", "න්ධ්", "ර්", "ය්",
    ]

    def __init__(self, profile: SinhalaProfile | None = None) -> None:
        super().__init__(profile=profile or SinhalaProfile())

    

    def compose(self, text: str) -> str:
        """Compose decomposed Sinhala sequence into standard graphemes."""
        if not text:
            return ""

        from grapheme_kit.core.segmenter import UnicodeSegmenter
        gr = UnicodeSegmenter().segment(text)
        new_string=''
        i = 0
        if gr[0] in self.SINHALA_VOWELS:
            new_string += gr[0]
            i+=1
        while i<len(gr):
            while gr[i]+'\u200d'+gr[i+1] in self.ZWJ_CHARS or gr[i+1] in self.ZWJ_CHARS:
                new_string+=gr[i]+'\u200d'
                i+=1
            if gr[i+1] in self.SINHALA_VOWELS:
                if gr[i+1]=='අ':
                    new_string+=gr[i][:-1]
                else:
                    new_string += gr[i][:-1]+self.SINHALA_ACCENT_SYMBOLS[self.SINHALA_VOWELS.index(gr[i+1])]
                i+=2
            else:
                new_string+=gr[i]
                i+=1
        return new_string

