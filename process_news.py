import os
import json
import requests
from datetime import datetime

API_KEY = os.environ.get("NEWSAPI_KEY")

QUERY = (
    '"NSE" OR '
    '"BSE" OR '
    '"Sensex" OR '
    '"Nifty" OR '
    '"stock market" OR '
    '"earnings" OR '
    '"IPO" OR '
    '"capex" OR '
    '"order" OR '
    '"investment"'
)

DOMAINS = (
    "economictimes.indiatimes.com,"
    "moneycontrol.com,"
    "livemint.com,"
    "business-standard.com,"
    "thehindubusinessline.com,"
    "cnbctv18.com,"
    "zeebiz.com"
)

URL = (
    f"https://newsapi.org/v2/everything?"
    f"q={QUERY}"
    f"&domains={DOMAINS}"
    f"&language=en"
    f"&sortBy=publishedAt"
    f"&pageSize=100"
    f"&apiKey={API_KEY}"
)

SECTOR_KEYWORDS = {
    "Banking": ["bank", "hdfc", "icici", "sbi"],
    "Defence": ["defence", "hal", "bel"],
    "Power": ["power", "electricity", "ntpc", "powergrid"],
    "Railways": ["railway", "railways", "rvnl", "irctc"],
    "Auto": ["auto", "motors", "vehicle", "ev"],
    "Telecom": ["telecom", "airtel", "jio", "5g"],
    "Pharma": ["pharma", "healthcare", "hospital"],
    "Metal": ["steel", "metal", "hindalco"],
    "Oil & Gas": ["oil", "gas", "ongc", "bpcl"],
}

POSITIVE_SCORES = {
    "order": 10,
    "contract": 10,
    "deal": 9,
    "capex": 8,
    "expansion": 8,
    "profit": 8,
    "investment": 7,
    "approval": 7,
    "growth": 6,
    "upgrade": 6,
    "gains": 3,
    "rally": 3
}

NEGATIVE_SCORES = {
    "debt": 10,
    "penalty": 9,
    "warning": 8,
    "strike": 8,
    "investigation": 8,
    "downgrade": 7,
    "resigns": 7,
    "loss": 6,
    "crash": 5,
    "decline": 4,
    "fall": 3,
    "drop": 3
}

def load_history():
    try:
        with open("sector-history.json", "r") as f:
            return json.load(f)
    except:
        return {
            "bullish": {},
            "risk": {},
            "lastUpdated": ""
        }

def save_history(history):
    with open("sector-history.json", "w") as f:
        json.dump(history, f, indent=2)

history = load_history()

response = requests.get(URL, timeout=30)
response.raise_for_status()

articles = response.json().get("articles", [])

processed_news = []
opportunities = []
risks = []

for article in articles:

    title = article.get("title", "")

    if not title:
        continue

    lower = title.lower()

    sector = "General"

    for sec, words in SECTOR_KEYWORDS.items():
        if any(word in lower for word in words):
            sector = sec
            break

    positive_score = 0
    negative_score = 0

    for word, score in POSITIVE_SCORES.items():
        if word in lower:
            positive_score += score

    for word, score in NEGATIVE_SCORES.items():
        if word in lower:
            negative_score += score

    if positive_score > 0:

        history["bullish"][sector] = (
            history["bullish"].get(sector, 0)
            + positive_score
        )

        opportunities.append({
            "headline": title,
            "sector": sector,
            "score": positive_score
        })

    if negative_score > 0:

        history["risk"][sector] = (
            history["risk"].get(sector, 0)
            + negative_score
        )

        risks.append({
            "headline": title,
            "sector": sector,
            "score": negative_score
        })

    processed_news.append({
        "headline": title,
        "sector": sector,
        "source": article.get(
            "source", {}
        ).get("name", "Unknown")
    })

history["lastUpdated"] = datetime.utcnow().strftime(
    "%Y-%m-%d %H:%M UTC"
)

save_history(history)

top_bullish = sorted(
    history["bullish"].items(),
    key=lambda x: x[1],
    reverse=True
)[:5]

top_risk = sorted(
    history["risk"].items(),
    key=lambda x: x[1],
    reverse=True
)[:5]

market_data = {
    "lastUpdated": history["lastUpdated"],

    "topBullishSectors": top_bullish,
    "topRiskSectors": top_risk,

    "bullishSector":
        top_bullish[0][0]
        if top_bullish
        else "None",

    "riskSector":
        top_risk[0][0]
        if top_risk
        else "None",

    "opportunities":
        sorted(
            opportunities,
            key=lambda x: x["score"],
            reverse=True
        )[:10],

    "risks":
        sorted(
            risks,
            key=lambda x: x["score"],
            reverse=True
        )[:10],

    "news":
        processed_news[:50]
}

with open(
    "news-data.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        market_data,
        f,
        indent=2
    )

print("Version 6 Engine Completed")
