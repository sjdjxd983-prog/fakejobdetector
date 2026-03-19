import requests
from bs4 import BeautifulSoup
import re

def analyze_job_url(url):
    risk = 0
    reasons = []

    if not url.startswith("https"):
        risk += 20
        reasons.append("Website is not secure (No HTTPS)")

    suspicious_words = ["job", "apply", "career", "placement"]
    if any(word in url.lower() for word in suspicious_words):
        risk += 10
        reasons.append("Suspicious domain naming")

    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text().lower()

        money_words = ["fee", "registration", "payment", "deposit", "pay"]
        urgency_words = ["urgent", "immediate", "limited", "hurry"]
        fake_phrases = ["no interview", "direct selection", "guaranteed job"]

        for word in money_words:
            if word in text:
                risk += 30
                reasons.append("Asking for money")

        for word in urgency_words:
            if word in text:
                risk += 15
                reasons.append("Urgency pressure tactics")

        for phrase in fake_phrases:
            if phrase in text:
                risk += 25
                reasons.append("Unrealistic hiring claims")

        if re.search(r'\b\d{10}\b', text):
            risk += 10
            reasons.append("Personal contact number used")

        if "gmail.com" in text or "yahoo.com" in text:
            risk += 10
            reasons.append("Personal email used")

    except:
        risk += 40
        reasons.append("Website not reachable or blocked")

    return min(risk, 100), list(set(reasons))
