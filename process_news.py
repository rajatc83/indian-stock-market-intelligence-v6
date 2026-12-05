import os
import json
import requests
from datetime import datetime

API_KEY = os.environ.get("NEWSAPI_KEY")

QUERY = (
    '"stocks to watch" OR '
    '"earnings" OR '
    '"results" OR '
    '"order win" OR '
    '"contract" OR '
    '"capex" OR '
    '"expansion" OR '
    '"NSE" OR '
    '"BSE" OR '
    '"stock market"'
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

    "Banking": [
        "bank", "banking",
        "hdfc", "icici",
        "sbi", "kotak",
        "indusind", "axis",
        "rbi", "repo rate"
    ],

    "NBFC": [
        "bajaj finance",
        "shriram finance",
        "cholamandalam",
        "nbfc",
        "finance company"
    ],

    "Insurance": [
        "insurance",
        "lic",
        "sbi life",
        "hdfc life",
        "icici prudential"
    ],

    "Defence": [
        "defence",
        "defense",
        "hal",
        "bel",
        "bharat electronics",
        "bharat dynamics",
        "data patterns"
    ],

    "Railways": [
        "railway",
        "railways",
        "rvnl",
        "railtel",
        "irctc",
        "titagarh",
        "texmaco",
        "irfc"
    ],

    "Power": [
        "power",
        "electricity",
        "ntpc",
        "powergrid",
        "adani power",
        "torrent power"
    ],

    "Renewables": [
        "renewable",
        "solar",
        "wind",
        "green energy",
        "ireda",
        "ntpc green"
    ],

    "Infrastructure": [
        "infrastructure",
        "construction",
        "road",
        "highway",
        "ncc",
        "adani port",
        "adani ports",
        "port"
    ],

    "Telecom": [
        "telecom",
        "airtel",
        "jio",
        "vodafone",
        "5g",
        "indus towers"
    ],

    "Auto": [
        "auto",
        "automobile",
        "vehicle",
        "motors",
        "ev",
        "electric vehicle",
        "tvs motor",
        "maruti",
        "tata motors"
    ],

    "Pharma": [
        "pharma",
        "healthcare",
        "hospital",
        "zydus",
        "dr reddy",
        "sun pharma",
        "apollo"
    ],

    "Metal": [
        "steel",
        "metal",
        "hindalco",
        "tata steel",
        "jsw steel",
        "vedanta"
    ],

    "Oil & Gas": [
        "oil",
        "gas",
        "ongc",
        "bpcl",
        "ioc"
    ],

    "IT": [
        "infosys",
        "tcs",
        "wipro",
        "hcltech",
        "tech mahindra",
        "software",
        "technology"
    ],

    "PSU": [
        "psu",
        "government company"
    ]
}

STOCK_KEYWORDS = {

    # Banking
    "HDFC Bank": ["hdfc bank"],
    "ICICI Bank": ["icici bank"],
    "SBI": ["state bank of india", "sbi"],
    "Kotak Bank": ["kotak bank"],
    "Axis Bank": ["axis bank"],
    "IndusInd Bank": ["indusind bank"],

    # NBFC
    "Bajaj Finance": ["bajaj finance"],
    "Shriram Finance": ["shriram finance"],
    "Cholamandalam": ["cholamandalam"],

    # Insurance
    "LIC": ["lic"],
    "SBI Life": ["sbi life"],
    "HDFC Life": ["hdfc life"],
    "ICICI Prudential": ["icici prudential"],

    # Railways
    "RVNL": ["rvnl"],
    "IRFC": ["irfc"],
    "RailTel": ["railtel"],
    "IRCTC": ["irctc"],
    "Titagarh": ["titagarh"],
    "Texmaco": ["texmaco"],

    # Defence
    "BEL": ["bharat electronics", "bel"],
    "HAL": ["hindustan aeronautics", "hal"],
    "BDL": ["bharat dynamics"],
    "Data Patterns": ["data patterns"],

    # Power
    "NTPC": ["ntpc"],
    "Power Grid": ["powergrid"],
    "Adani Power": ["adani power"],
    "Torrent Power": ["torrent power"],

    # Renewables
    "IREDA": ["ireda"],
    "NTPC Green": ["ntpc green"],
    "Adani Green": ["adani green"],

    # Infrastructure
    "Adani Ports": ["adani ports", "adani port"],
    "NCC": ["ncc"],
    "L&T": ["l&t", "larsen"],

    # Telecom
    "Bharti Airtel": ["airtel"],
    "Vodafone Idea": ["vodafone", "idea"],
    "Indus Towers": ["indus towers"],

    # Auto
    "Tata Motors": ["tata motors"],
    "TVS Motor": ["tvs motor"],
    "Maruti": ["maruti"],
    "Mahindra": ["mahindra"],

    # Pharma
    "Sun Pharma": ["sun pharma"],
    "Dr Reddy": ["dr reddy"],
    "Zydus": ["zydus"],
    "Apollo Hospitals": ["apollo"],

    # Metal
    "Tata Steel": ["tata steel"],
    "JSW Steel": ["jsw steel"],
    "Hindalco": ["hindalco"],
    "Vedanta": ["vedanta"],

    # IT
    "Infosys": ["infosys"],
    "TCS": ["tcs"],
    "Wipro": ["wipro"],
    "HCL Tech": ["hcltech", "hcl tech"],
    "Tech Mahindra": ["tech mahindra"]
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
    "agreement": 6,
    "record": 5,
    "wins": 5,
    "bags": 5,
    "strong": 3,
    "gains": 2,
    "rally": 2,
    "surges": 2
}

NEGATIVE_SCORES = {
    "debt": 10,
    "penalty": 9,
    "warning": 8,
    "strike": 8,
    "investigation": 8,
    "downgrade": 7,
    "resigns": 7,
    "slowdown": 6,
    "loss": 6,
    "weakness": 5,
    "crash": 5,
    "decline": 4,
    "fall": 3,
    "drop": 3,
    "protest": 3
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


def load_stock_history():
    try:
        with open("stock-history.json", "r") as f:
            return json.load(f)
    except:
        return {
            "bullish": {},
            "risk": {},
            "lastUpdated": ""
        }


def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


history = load_history()
with open("company_master.json", "r") as f:
    COMPANY_MASTER = json.load(f)
stock_history = load_stock_history()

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

    stock = None

for sector_name, company_list in COMPANY_MASTER.items():

    for company in company_list:

        if company.lower() in lower:

            stock = company

            if sector == "General":
                sector = sector_name

            break

    if stock:
        break
        if any(word in lower for word in keywords):
            stock = stock_name
            break

    positive_score = sum(
        score
        for word, score in POSITIVE_SCORES.items()
        if word in lower
    )

    negative_score = sum(
        score
        for word, score in NEGATIVE_SCORES.items()
        if word in lower
    )

    if positive_score > 0:

        if sector != "General":
            history["bullish"][sector] = (
                history["bullish"].get(sector, 0)
                + positive_score
            )

        if stock:
            stock_history["bullish"][stock] = (
                stock_history["bullish"].get(stock, 0)
                + positive_score
            )

        opportunities.append({
    "headline": title,
    "sector": sector,
    "stock": stock,
    "score": positive_score,
    "url": article.get("url", "")
})

    if negative_score > 0:

        if sector != "General":
            history["risk"][sector] = (
                history["risk"].get(sector, 0)
                + negative_score
            )

        if stock:
            stock_history["risk"][stock] = (
                stock_history["risk"].get(stock, 0)
                + negative_score
            )

        risks.append({
    "headline": title,
    "sector": sector,
    "stock": stock,
    "score": negative_score,
    "url": article.get("url", "")
})

    processed_news.append({
    "headline": title,
    "sector": sector,
    "stock": stock,
    "source": article.get(
        "source", {}
    ).get("name", "Unknown"),
    "url": article.get("url", "")
})

history["lastUpdated"] = datetime.utcnow().strftime(
    "%Y-%m-%d %H:%M UTC"
)

stock_history["lastUpdated"] = history["lastUpdated"]

save_json(
    "sector-history.json",
    history
)

save_json(
    "stock-history.json",
    stock_history
)

top_bullish = [
    {
        "sector": k,
        "score": v
    }
    for k, v in sorted(
        history["bullish"].items(),
        key=lambda x: x[1],
        reverse=True
    )
    if k != "General"
][:5]

top_risk = [
    {
        "sector": k,
        "score": v
    }
    for k, v in sorted(
        history["risk"].items(),
        key=lambda x: x[1],
        reverse=True
    )
    if k != "General"
][:5]

sector_health = {}

for sector in (
    set(history["bullish"].keys()) |
    set(history["risk"].keys())
):

    if sector == "General":
        continue

    sector_health[sector] = (
        history["bullish"].get(sector, 0)
        -
        history["risk"].get(sector, 0)
    )

top_health = sorted(
    [
        {
            "sector": k,
            "score": v
        }
        for k, v in sector_health.items()
    ],
    key=lambda x: x["score"],
    reverse=True
)[:5]

top_bullish_stocks = [
    {
        "stock": k,
        "score": v
    }
    for k, v in sorted(
        stock_history["bullish"].items(),
        key=lambda x: x[1],
        reverse=True
    )
][:10]

top_risk_stocks = [
    {
        "stock": k,
        "score": v
    }
    for k, v in sorted(
        stock_history["risk"].items(),
        key=lambda x: x[1],
        reverse=True
    )
][:10]

market_data = {

    "lastUpdated": history["lastUpdated"],

    "bullishSector":
        top_bullish[0]["sector"]
        if top_bullish else "None",

    "riskSector":
        top_risk[0]["sector"]
        if top_risk else "None",

    "emergingTheme":
        top_health[0]["sector"]
        if top_health else "None",

    "topBullishSectors":
        top_bullish,

    "topRiskSectors":
        top_risk,

    "topSectorHealth":
        top_health,

    "topEmergingThemes":
        top_health,

    "topBullishStocks":
        top_bullish_stocks,

    "topRiskStocks":
        top_risk_stocks,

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

save_json(
    "news-data.json",
    market_data
)

print("Version 6.4 Intelligence Engine Completed")
