import math
from collections import Counter
from urllib.parse import urlparse
import tldextract
from rapidfuzz.distance import Levenshtein

BRANDS = [
    "google",
    "paypal",
    "amazon",
    "flipkart",
    "paytm",
    "phonepe",
    "sbi",
    "hdfcbank",
    "icicibank",
    "axisbank",
    "microsoft",
    "apple",
    "netflix",
    "facebook",
    "instagram",
    "whatsapp",
    "irctc",
    "linkedin",
    "dropbox",
    "hotstar",
    "myntra",
]
SUSPICIOUS_TLDS = {
    "tk",
    "ml",
    "ga",
    "cf",
    "gq",
    "xyz",
    "top",
    "click",
    "zip",
    "work",
    "support",
    "country",
}
_LEET = str.maketrans("0345", "oeas")


def _entropy(s):
    if not s:
        return 0.0
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values())


def brand_features(url: str) -> dict:
    url = url.strip("[]().,;\"'")
    ext = tldextract.extract(url)
    label = ext.domain.lower()

    try:
        path = urlparse(url if "://" in url else "http://" + url).path.lower()
    except ValueError:
        path = ""

    variants = {
        label,
        label.translate(_LEET),
        label.replace("1", "l"),
        label.replace("1", "i"),
    }
    long_brands = [b for b in BRANDS if len(b) >= 5]
    min_dist = min(
        (
            Levenshtein.distance(v, b)
            for v in variants
            for b in long_brands
        ),
        default=99,
    )

    is_brand = int(label in BRANDS)
    return {
        "domain_length": len(label),
        "domain_entropy": round(_entropy(label), 3),
        "domain_digit_ratio": sum(c.isdigit() for c in label)
        / max(len(label), 1),
        "domain_hyphens": label.count("-"),
        "suspicious_tld": int(ext.suffix.split(".")[-1] in SUSPICIOUS_TLDS),
        "is_brand_domain": is_brand,
        "min_brand_distance": min_dist,
        "typosquat_flag": int(not is_brand and 0 < min_dist <= 2),
        "brand_in_subdomain_or_path": int(
            not is_brand
            and any(b in (ext.subdomain.lower() + "/" + path) for b in BRANDS)
        ),
    }


def extract_url_features(url: str) -> dict:
    url = url.strip("[]().,;\"'")
    ext = tldextract.extract(url)

    feats = {
        "length_url": len(url),
        "length_hostname": len(ext.fqdn),
        "ip": int(
            any(c.isdigit() for c in ext.domain) and len(ext.domain.split(".")) == 4
        ),
        "nb_dots": url.count("."),
        "nb_hyphens": url.count("-"),
        "nb_at": url.count("@"),
        "nb_qm": url.count("?"),
        "nb_and": url.count("&"),
        "nb_or": url.count("|"),
        "nb_eq": url.count("="),
        "nb_underscore": url.count("_"),
        "nb_tilde": url.count("~"),
        "nb_percent": url.count("%"),
        "https_token": int("https" in url.lower()),
        "ratio_digits": sum(c.isdigit() for c in url) / max(len(url), 1),
        "shortened": int(
            ext.domain in ["bit", "goo", "tinyurl", "t", "ow", "is"]
        ),
    }
    feats.update(brand_features(url))
    return feats