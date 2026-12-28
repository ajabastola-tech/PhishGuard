
import re
from urllib.parse import urlparse

SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "password",
    "signin",
    "banking",
    "wallet",
    "confirm"
]

SHORTENED_DOMAINS = [
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "shorturl.at",
    "cutt.ly"
]


def scan_url(url):
    if not isinstance(url, str) or not url.strip():
        return {"error": "Please enter a URL."}

    url = url.strip()

    if len(url) > 2048:
        return {"error": "URL is too long."}

    if not re.match(r"^https?://", url, re.IGNORECASE):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if parsed.scheme not in ["http", "https"] or not hostname:
            return {"error": "Invalid website URL."}

        hostname = hostname.lower()

        if not re.fullmatch(
            r"[a-z0-9.-]+", hostname
        ):
            return {"error": "Invalid domain name."}

    except ValueError:
        return {"error": "Invalid website URL."}

    score = 0
    findings = []

    def add_finding(points, message):
        nonlocal score
        score += points
        findings.append(message)

    if parsed.scheme == "http":
        add_finding(15, "Website does not use HTTPS.")

    if "@" in url:
        add_finding(20, "URL contains an unusual @ symbol.")

    if len(url) > 100:
        add_finding(10, "URL is unusually long.")

    if hostname.count(".") > 3:
        add_finding(10, "Domain contains many subdomains.")

    if re.search(r"\d+\.\d+\.\d+\.\d+", hostname):
        add_finding(25, "Website uses an IP address instead of a domain name.")

    if "-" in hostname:
        add_finding(10, "Domain contains hyphens.")

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in url.lower():
            add_finding(
                5,
                f"Suspicious keyword detected: {keyword}"
            )

    if hostname in SHORTENED_DOMAINS:
        add_finding(
            20,
            "URL uses a known URL shortening service."
        )

    score = min(score, 100)

    if score >= 60:
        risk = "High"
    elif score >= 30:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "url": url,
        "domain": hostname,
        "https": parsed.scheme == "https",
        "risk_score": score,
        "risk_level": risk,
        "findings": findings,
        "message": "This is a heuristic assessment, not proof that a website is malicious."
    }
