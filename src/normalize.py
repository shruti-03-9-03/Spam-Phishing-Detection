import re
import unicodedata

ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"), None)

# Cyrillic/Greek lookalikes -> Latin
HOMOGLYPHS = str.maketrans({
    "а": "a",
    "е": "e",
    "о": "o",
    "р": "p",
    "с": "c",
    "х": "x",
    "у": "y",
    "і": "i",
    "ѕ": "s",
    "ј": "j",
    "ο": "o",
    "α": "a",
    "ρ": "p",
    "ν": "v",
    "ι": "i",
})
LEET = str.maketrans(
    {"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s"}
)


def _deleet(tok: str) -> str:
  letters = sum(c.isalpha() for c in tok)
  leet = sum(c in "013457@$" for c in tok)
  # only touch mixed tokens like "fr33"; leave "150p", "81010", "4u" alone
  if letters >= 2 and leet and leet <= letters:
    return tok.translate(LEET)
  return tok


def normalize(text: str) -> str:
  text = unicodedata.normalize("NFKC", text)  # fullwidth/styled -> plain
  text = text.translate(ZERO_WIDTH).translate(
      HOMOGLYPHS
  )  # invisible chars, lookalikes
  text = " ".join(_deleet(t) for t in text.split())  # fr33 -> free
  # "f r e e" / "f.r.e.e" -> "free" (needs 4+ letters so "U R a" is safe)
  text = re.sub(
      r"\b(?:[A-Za-z][\s.\-*_]){3,}[A-Za-z]\b",
      lambda m: re.sub(r"[\s.\-*_]", "", m.group()),
      text,
  )
  text = re.sub(r"(.)\1{2,}", r"\1\1", text)  # freeeeee -> free
  return text