"""Reference-backed checks for Devanagari, Kannada, Malayalam and Sinhala decomposition.

Each expectation comes from a primary source (Unicode 18.0):
  [CH12]  Unicode Core Spec ch. 12 "South and Central Asia-I"
          https://www.unicode.org/versions/latest/core-spec/chapter-12/
  [UD]    UnicodeData.txt (vowel-sign / independent-vowel pairs, canonical decompositions)
          https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt
  [NL]    NamesList.txt (Malayalam U+0D57 usage)
          https://www.unicode.org/Public/UCD/latest/ucd/NamesList.txt
  [GBP]   GraphemeBreakProperty.txt (anusvara/visarga are SpacingMark, i.e. part of the syllable)
          https://www.unicode.org/Public/UCD/latest/ucd/auxiliary/GraphemeBreakProperty.txt
Decomposition convention: consonant grapheme -> consonant + virama + independent vowel;
a bare consonant carries the inherent vowel; anusvara / visarga / candrabindu stay with the vowel.
"""

import pytest

from grapheme_kit import Graphemizer, compose, decompose

CASES = [
    # --- Devanagari ---
    ("डॉ", "ड्ऑ"),        # ॉ U+0949 <-> ऑ U+0911 [UD]; e.g. डॉक्टर
    ("कॅ", "क्ऍ"),        # ॅ U+0945 <-> ऍ U+090D [UD]
    ("कृ", "क्ऋ"),        # ृ U+0943 <-> ऋ U+090B [UD]
    ("हिं", "ह्इं"),       # anusvara follows the matra, applies to the syllable [CH12 R10]
    ("माँ", "म्आँ"),       # candrabindu, same rule [CH12 R10]
    ("दुः", "द्उः"),       # visarga [GBP SpacingMark]
    ("ळ", "ळ्अ"),         # Marathi LLA, inherent vowel [CH12 §12.1]
    ("ॐ", "ॐ"),           # Om is a letter with no decomposition [UD]
    ("म्", "म्"),         # dead consonant stays as is [CH12 §12.1]
    ("ओ", "ओ"),           # independent vowel stays independent [CH12 Table 12-1]
    # --- Kannada ---
    ("ಕೀ", "ಕ್ಈ"),        # ೀ = ಿ + ೕ canonically, still one sign <-> ಈ [UD]
    ("ಕೇ", "ಕ್ಏ"),        # ೇ = ೆ + ೕ [UD]
    ("ಕೈ", "ಕ್ಐ"),        # ೈ = ೆ + ೖ [UD]
    ("ಕೊ", "ಕ್ಒ"),        # ೊ = ೆ + ೂ, must not read as ಎ + ಊ [UD]
    ("ಕೋ", "ಕ್ಓ"),        # ೋ = ೊ + ೕ [UD]
    ("ಕಂ", "ಕ್ಅಂ"),       # anusvara after inherent vowel [GBP]
    ("ಕೊಂ", "ಕ್ಒಂ"),      # anusvara after a two-part vowel [GBP]
    ("ದುಃ", "ದ್ಉಃ"),      # visarga [GBP]
    # --- Malayalam ---
    ("കേ", "ക്ഏ"),        # േ U+0D47 <-> ഏ U+0D0F [UD]
    ("കൊ", "ക്ഒ"),        # ൊ = െ + ാ [UD]
    ("കൗ", "ക്ഔ"),        # modern au: U+0D57 alone [NL]
    ("ളം", "ള്അം"),       # anusvara [GBP]
    ("ലും", "ല്ഉം"),      # anusvara after a vowel sign [GBP]
    ("ൻ", "ൻ"),           # chillu: atomic dead consonant, no decomposition [CH12 "Chillu Forms", UD]
    ("ത്", "ത്"),         # word-final candrakkala stays [CH12 Table 12-38]
    # --- Sinhala ---
    ("කි", "ක්ඉ"),        # ි U+0DD2 <-> ඉ U+0D89 (regression: was the Armenian U+056B) [UD]
]


@pytest.mark.parametrize("text,expected", CASES)
def test_decompose_follows_script_rules(text, expected):
    assert decompose(text) == expected


@pytest.mark.parametrize("text,_", CASES)
def test_round_trip(text, _):
    assert compose(decompose(text)) == text


@pytest.mark.parametrize("text", [
    "डॉक्टर", "हिंदी", "दुःख", "र्‍या",            # Devanagari incl. eyelash ra (ZWJ) [CH12]
    "ಬೆಂಗಳೂರು", "ಕನ್ನಡ",                               # Kannada
    "കേരളം", "അവൻ",                                    # Malayalam
    "සිංහල", "ක්‍රියා",                             # Sinhala
    "කාර්ය",                                             # plain hal + ya: no ZWJ may be added
    "තාක්‍ෂණික", "අමාත්‍යාංශය", "කෙන්යාවේ",     # touching kṣa, yansaya + anusvara, plain hal + ya
])
def test_word_round_trip(text):
    assert compose(decompose(text)) == text


@pytest.mark.parametrize("legacy,atomic", [
    ("അവന്‍", "അവൻ"),                # word-final legacy chillu-n
    ("കാര്‍ത്തിക", "കാർത്തിക"),        # legacy chillu-rr before a consonant
])
def test_malayalam_legacy_chillu_equals_atomic(legacy, atomic):
    # [CH12] "Legacy Chillu Sequences": C + chandrakkala + ZWJ is the same letter as the atomic chillu
    assert compose(decompose(legacy)) == atomic
    assert [g for g in Graphemizer(legacy)] == [g for g in Graphemizer(atomic)]
