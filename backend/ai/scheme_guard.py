import re
from integrations.government_api import OFFICIAL_GOVERNMENT_SCHEMES, VALID_GOV_DOMAINS


def analyze_scheme_authenticity(
    scheme_name: str,
    submitted_text: str | None = None,
    submitted_url: str | None = None,
) -> dict:
    """
    AgriNexa Scheme Guard: Anti-Fraud and Government Verification Engine.
    Evaluates:
    - Official naming match
    - URL domain validity (.gov.in / .nic.in)
    - Fraud indicators (demanding registration fees, personal UPI, whatsapp links)
    Returns: VERIFIED, NEEDS_VERIFICATION, or HIGH_RISK with detailed reasons.
    """
    combined_text = f"{scheme_name} {submitted_text or ''} {submitted_url or ''}".lower()
    
    fraud_flags = []
    trust_score = 50.0  # Base neutral

    # 1. High-risk payment demands
    payment_patterns = [
        r"pay\s*(rs\.?|inr|₹)?\s*\d+",
        r"registration\s*fee",
        r"processing\s*fee",
        r"security\s*deposit",
        r"upfront\s*charge",
        r"send\s*money",
        r"@okaxis|@okhdfcbank|@paytm|@ybl|@upi",
    ]
    for pattern in payment_patterns:
        if re.search(pattern, combined_text):
            fraud_flags.append(f"Suspicious fee / personal UPI demand detected matching '{pattern}'. Genuine government schemes never ask for registration fees via personal UPI.")
            trust_score -= 35.0

    # 2. Suspicious URL/Link analysis
    if submitted_url:
        url_lower = submitted_url.lower()
        is_gov_domain = any(domain in url_lower for domain in VALID_GOV_DOMAINS)
        if is_gov_domain:
            trust_score += 40.0
        else:
            suspicious_tlds = [".xyz", ".top", ".club", ".icu", ".site", ".live", "bit.ly", "tinyurl", "t.me", "chat.whatsapp"]
            if any(tld in url_lower for tld in suspicious_tlds):
                fraud_flags.append(f"Non-governmental domain or shortlink ({submitted_url}). Official schemes only operate on .gov.in or .nic.in.")
                trust_score -= 30.0
            else:
                fraud_flags.append(f"Domain is not an official government portal (.gov.in).")
                trust_score -= 10.0

    # 3. Urgency / Lottery / Scams
    urgency_words = ["lottery winner", "congratulations selected", "click immediately", "claim within 2 hours", "double your money"]
    for word in urgency_words:
        if word in combined_text:
            fraud_flags.append(f"Scam pressure keyword detected: '{word}'.")
            trust_score -= 25.0

    # 4. Match against official schemes database
    matched_scheme = None
    for official in OFFICIAL_GOVERNMENT_SCHEMES:
        name_clean = official["name"].lower()
        code_clean = (official["code"] or "").lower()
        if code_clean and code_clean in combined_text:
            matched_scheme = official
            break
        if official["code"].lower() in scheme_name.lower() or any(w in scheme_name.lower() for w in name_clean.split() if len(w) > 4):
            matched_scheme = official
            break

    if matched_scheme:
        trust_score += 25.0

    trust_score = max(0.0, min(100.0, trust_score))

    # Determine status
    if len(fraud_flags) >= 2 or trust_score < 30.0:
        status = "HIGH_RISK"
        recommendation = "🚨 CAUTION: High probability of financial fraud or deceptive phishing. Do NOT transfer funds, share OTPs, or click suspicious links."
    elif matched_scheme and trust_score >= 70.0 and len(fraud_flags) == 0:
        status = "VERIFIED"
        recommendation = f"✅ Official Government Initiative: Verified against {matched_scheme['name']}. Apply only through official portal: {matched_scheme['official_website']}."
    else:
        status = "NEEDS_VERIFICATION"
        recommendation = "⚠️ Needs Verification: Details could not be unambiguously confirmed against verified central databases. Please verify with your local Block Agricultural Officer (BAO) or Krishi Vigyan Kendra (KVK)."

    return {
        "scheme_name": scheme_name,
        "status": status,
        "trust_score": round(trust_score, 1),
        "risk_indicators": fraud_flags,
        "recommendation": recommendation,
        "matched_official_scheme": matched_scheme,
        "disclaimer": "Official government gazettes and ministry portals have ultimate legal authority. When in doubt, consult local agricultural extension officers.",
    }
