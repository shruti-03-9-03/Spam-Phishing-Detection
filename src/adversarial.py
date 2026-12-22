import random

random.seed(42)

CYR = {"a": "а", "e": "е", "o": "о", "p": "р", "c": "с", "x": "х", "y": "у", "i": "і"}
LEET_MAP = {"a": "4", "e": "3", "i": "1", "o": "0", "s": "5", "t": "7"}
KEYWORDS = [
    "free",
    "win",
    "prize",
    "claim",
    "urgent",
    "cash",
    "offer",
    "winner",
    "reward",
]


def leetspeak(t, p=0.4):
  return "".join(
      LEET_MAP.get(c.lower(), c) if random.random() < p else c for c in t
  )


def homoglyph(t, p=0.5):
  return "".join(CYR.get(c, c) if random.random() < p else c for c in t)


def zero_width(t, p=0.3):
  return "".join(
      c + ("\u200b" if c.isalpha() and random.random() < p else "") for c in t
  )


def keyword_spacing(t):
  for kw in KEYWORDS:
    t = t.replace(kw, " ".join(kw)).replace(kw.upper(), " ".join(kw.upper()))
  return t


def char_repeat(t, p=0.2):
  return "".join(c * 3 if c.isalpha() and random.random() < p else c for c in t)


ATTACKS = {
    "leetspeak": leetspeak,
    "homoglyph": homoglyph,
    "zero_width": zero_width,
    "keyword_spacing": keyword_spacing,
    "char_repeat": char_repeat,
}