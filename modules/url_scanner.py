import re
from urllib.parse import urlparse

SHORTENERS = {"bit.ly","tinyurl.com","t.co","is.gd","ow.ly","buff.ly","cutt.ly","rb.gy"}
SUSPICIOUS_WORDS = {"login","verify","update","secure","account","wallet","banking","password","confirm","free","gift","prize","claim","urgent"}
def analyze_url(value):
    value = (value or "").strip()
    if not value:
        return {"error": "Enter a URL to analyze."}
    if len(value) > 2048:
        return {"error": "URL is too long to analyze."}
    candidate = value if "://" in value else "https://" + value
    try:
        parsed = urlparse(candidate)
        host = parsed.hostname or ""
        if not host or "." not in host:
            return {"error": "Please enter a valid domain or URL, such as example.com."}
        if any(ch.isspace() for ch in candidate):
            return {"error": "The URL contains spaces. Check the input and try again."}
    except Exception:
        return {"error": "The URL format could not be parsed."}
    indicators = []
    if parsed.scheme.lower() != "https":
        indicators.append({"name":"No HTTPS", "detail":"The URL does not use HTTPS. This does not alone prove malicious intent, but data may not be protected in transit."})
    if re.fullmatch(r"(?:\d{1,3}\.){3}\d{1,3}", host):
        indicators.append({"name":"IP address host", "detail":"The destination is written as an IP address instead of a recognizable domain."})
    if host.lower() in SHORTENERS:
        indicators.append({"name":"URL shortener", "detail":"A shortened link hides the final destination until expanded safely."})
    if "@" in parsed.netloc:
        indicators.append({"name":"At-sign in address", "detail":"The URL contains user-info syntax that can disguise the actual host."})
    if host.count("-") >= 2 or len(host) > 45:
        indicators.append({"name":"Unusual domain pattern", "detail":"The host has an unusually long name or several hyphens."})
    if host.count(".") >= 4:
        indicators.append({"name":"Many subdomains", "detail":"Multiple subdomains can make a lookalike address harder to recognize."})
    if re.search(r"%[0-9a-fA-F]{2}|\\\\x[0-9a-fA-F]{2}", candidate):
        indicators.append({"name":"Encoded characters", "detail":"Encoded characters may obscure parts of the address."})
    hits = sorted({w for w in SUSPICIOUS_WORDS if w in (host + parsed.path + parsed.query).lower()})
    if hits:
        indicators.append({"name":"Sensitive-action wording", "detail":"Contains terms often used in credential or prize lures: " + ", ".join(hits[:8]) + "."})
    if len(candidate) > 120:
        indicators.append({"name":"Unusually long URL", "detail":"Long URLs can hide confusing paths or tracking parameters."})
    score = max(5, 100 - len(indicators)*17)
    risk = "Low" if score >= 75 else ("Medium" if score >= 45 else "High")
    recs = ["Do not enter passwords, OTPs or payment details unless you independently verify the organization and domain."]
    if parsed.scheme != "https": recs.append("Avoid submitting information on this address; look for the organization's official HTTPS website independently.")
    if host.lower() in SHORTENERS: recs.append("Verify the final destination through a trusted link-expansion or security process before opening it.")
    recs.append("When in doubt, contact the organization using a number or website you already trust.")
    return {"risk":risk,"score":score,"summary":f"Structural inspection completed for host: {host}. The URL was not opened and no reputation database was queried.","indicators":indicators,"recommendations":recs,"host":host,"scheme":parsed.scheme}
