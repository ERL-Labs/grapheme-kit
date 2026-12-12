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
        while i<len(gr):
            nxt = gr[i+1] if i+1 < len(gr) else ''
            # Hal letter before ර් / ය් or inside a ZWJ_CHARS pair: put the ZWJ back
            nxt_hal = nxt[:1] + '්'   # next letter in hal form, so rare signs (ෟ, ෳ) on it don't hide the pair
            if gr[i].endswith('්') and nxt and (nxt_hal in self.ZWJ_CHARS or gr[i]+nxt_hal in self.ZWJ_CHARS):
                new_string+=gr[i]+'\u200d'
                i+=1
                continue
            # Anusvara / visarga ride on the vowel: ඉං -> ඉ + ං
            vowel, mods = nxt, ''
            if nxt[-1:] in ('ං', 'ඃ') and nxt not in self.SINHALA_VOWELS:
                vowel, mods = nxt[:-1], nxt[-1]
            if gr[i].endswith('්') and vowel in self.SINHALA_VOWELS:
                new_string += gr[i][:-1]+self.SINHALA_ACCENT_SYMBOLS[self.SINHALA_VOWELS.index(vowel)]+mods
                i+=2
            else:
                new_string+=gr[i]
                i+=1
        return new_string

