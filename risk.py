import re

# each group has a label, a weight and the phrases that point to it
groups = [
    ("data leak", 3, ["database", "dump", "leak", "records", "customer data", "patient", "combo list"]),
    ("stolen access", 4, ["rdp", "vpn credentials", "domain admin", "initial access", "foothold", "admin level"]),
    ("ransomware", 5, ["ransomware", "affiliate", "leak site", "countdown", "encrypt"]),
    ("fraud kit", 3, ["phishing", "otp", "sim swap", "business email compromise", "stealer", "fake passports"]),
    ("exploit sale", 5, ["zero day", "remote code execution", "loader", "bypasses"]),
    ("attack for hire", 3, ["ddos", "for hire", "300 gbps"]),
    ("insider", 4, ["insider", "inside help", "retail outlets"]),
]


def rate(text):
    low = text.lower()
    total = 0
    tags = []
    for label, weight, words in groups:
        found = [w for w in words if re.search(r"\b" + re.escape(w) + r"\b", low)]
        if found:
            total += weight * len(found)
            tags.append(label)
    if total >= 8:
        level = "high"
    elif total >= 4:
        level = "medium"
    elif total > 0:
        level = "low"
    else:
        level = "none"
    return level, total, tags
