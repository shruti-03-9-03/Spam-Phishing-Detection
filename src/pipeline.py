import joblib
import pandas as pd
import re
from src.preprocess_text import clean_text
from src.url_features import extract_url_features

# Load trained models from the models directory
spam_model = joblib.load("models/spam_model.pkl")
url_model = joblib.load("models/url_model.pkl")
url_feature_names = joblib.load("models/url_feature_names.pkl")


def analyze_url(url: str) -> dict:
    """Stage 2: Map live URL to UCI model features + typosquatting checks."""
    url = url.strip("[]().,;\"'")
    raw = extract_url_features(url)

    L = raw.get("length_url", 0)
    dots = raw.get("nb_dots", 0)
    clean_values = {
        "having_IPhaving_IP_Address": -1 if raw.get("ip", 0) else 1,
        "URLURL_Length": 1 if L < 54 else (0 if L <= 75 else -1),
        "Shortining_Service": -1 if raw.get("shortened", 0) else 1,
        "having_At_Symbol": -1 if raw.get("nb_at", 0) > 0 else 1,
        "double_slash_redirecting": -1 if url.rfind("//") > 7 else 1,
        "Prefix_Suffix": -1 if raw.get("domain_hyphens", 0) > 0 else 1,
        "having_Sub_Domain": 1 if dots <= 2 else (0 if dots == 3 else -1),
        "SSLfinal_State": 1 if url.lower().startswith("https://") else -1,
        "HTTPS_token": -1 if ("https" in url.lower() and not url.lower().startswith("https://")) else 1,
    }

    # Match exact column names (handling trailing spaces) and default missing UCI columns to 1
    mapped = {col: clean_values.get(col.strip(), 1) for col in url_feature_names}
    feats_df = pd.DataFrame([mapped])[url_feature_names]
    p = float(url_model.predict_proba(feats_df)[0][1])

    # Verified legitimate brand domain with no red flags
    if (
        raw.get("is_brand_domain", 0)
        and not raw.get("suspicious_tld", 0)
        and not raw.get("ip", 0)
        and raw.get("nb_at", 0) == 0
    ):
        p = min(p, 0.05)

    # Boost probability if rapidfuzz detects typosquatting, brand abuse, or suspicious TLD
    if raw.get("typosquat_flag", 0) or raw.get("brand_in_subdomain_or_path", 0):
        p = max(p, 0.90)
    if raw.get("suspicious_tld", 0):
        p = max(p, 0.80)

    return {
        "url": url,
        "phishing_prob": p,
        "label": "phishing" if p >= 0.5 else "legitimate",
    }


def aggregate_scores(text_score: float, url_scores: list) -> str:
    """Smart aggregation: use text score directly if no URLs exist."""
    if not url_scores:
        composite = text_score
    else:
        max_url_prob = max(url_scores)
        if max_url_prob >= 0.75:
            composite = max(max_url_prob, text_score)
        elif max_url_prob < 0.15 and text_score < 0.70:
            composite = min(text_score * 0.4, 0.25)
        else:
            composite = (0.4 * text_score) + (0.6 * max_url_prob)

    if composite >= 0.70:
        return f"HIGH RISK (Score: {composite:.1%})"
    elif composite >= 0.35:
        return f"MEDIUM RISK / SUSPICIOUS (Score: {composite:.1%})"
    else:
        return f"LOW RISK / SAFE (Score: {composite:.1%})"


def analyze_message(text: str) -> dict:
    """Two-Stage End-to-End Pipeline Execution."""
    # Stage 1: Text Spam Analysis
    cleaned = clean_text(text, norm=True)
    text_prob = float(spam_model.predict_proba([cleaned])[0][1])

    # Extract unique URLs cleanly (ignoring Markdown brackets/parentheses)
    url_pattern = r'https?://[^\s\]\)]+|www\.[^\s\]\)]+'
    raw_urls = list(dict.fromkeys(re.findall(url_pattern, text)))

    analyzed_urls = []
    url_probabilities = []

    for u in raw_urls:
        url_result = analyze_url(u)
        analyzed_urls.append(url_result)
        url_probabilities.append(url_result["phishing_prob"])

    # Determine final verdict using dynamic score aggregation
    verdict = aggregate_scores(text_prob, url_probabilities)

    return {
        "spam_prob": text_prob,
        "urls": analyzed_urls,
        "verdict": verdict,
    }