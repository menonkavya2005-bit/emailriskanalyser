
import re
from urllib.parse import urlparse

# Words commonly used to create urgency
URGENT_WORDS = [
    "immediately",
    "urgent",
    "act now",
    "account suspended",
    "verify now",
    "limited time",
    "within 24 hours"
]

# Requests for sensitive information
SENSITIVE_WORDS = [
    "password",
    "otp",
    "bank details",
    "credit card",
    "pin",
    "cvv",
    "verification code"
]

# Common URL shorteners
SHORTENERS = [
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "rb.gy",
    "tiny.cc",
    "shorturl.at",
    "lnk.example"
]

# Fictional official brand domains
BRANDS = {
    "examplebank": "examplebank.example",
    "quickpay": "quickpay.example",
    "shopkart": "shopkart.example",
    "greenfield": "greenfield.example",
    "cloudbox": "cloudbox.example",
    "trackpost": "trackpost.example"
}


# Extract URLs from email content
def extract_links(text):
    return re.findall(
        r'https?://[^\s<>"]+',
        text,
        re.IGNORECASE
    )


# Analyze an email
def analyze_email(subject, body, sender=""):

    text = (subject + " " + body + " " + sender).lower()

    score = 0
    reasons = []

    # 1. Check urgent language
    for word in URGENT_WORDS:
        if word in text:
            score += 2
            reasons.append(
                "Urgent language detected: " + word
            )

    # 2. Check sensitive information requests
    for word in SENSITIVE_WORDS:
        pattern = r"(?<!\w)" + re.escape(word) + r"(?!\w)"

        if re.search(pattern, text):
            score += 4
            reasons.append(
                "Sensitive information term detected: " + word
            )

    # 3. Extract and inspect links
    links = extract_links(text)

    for link in links:

        host = urlparse(link).hostname or ""
        host = host.lower()

        # Check shortened URLs
        if host in SHORTENERS:
            score += 3
            reasons.append(
                "URL shortener detected: " + host
            )

        # Check raw IP address links
        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
            score += 4
            reasons.append(
                "Link uses a raw IP address"
            )

        # Check lookalike brand domains
        normalized_host = host.translate(str.maketrans({
            "0": "o",
            "1": "i",
            "3": "e",
            "4": "a",
            "5": "s",
            "7": "t"
        }))

        for brand, official_domain in BRANDS.items():

            if (
                brand in normalized_host
                and host != official_domain
                and not host.endswith("." + official_domain)
            ):
                score += 6
                reasons.append(
                    "Possible lookalike domain: " + host
                )
                break

    # 4. Assign risk level
    if score >= 6:
        label = "High"

    elif score >= 3:
        label = "Medium"

    else:
        label = "Low"

    # 5. Add explanation if no warning signs are found
    if not reasons:
        reasons.append(
            "No configured warning signs detected"
        )

    return {
        "score": min(score, 100),
        "label": label,
        "reasons": reasons
    }
