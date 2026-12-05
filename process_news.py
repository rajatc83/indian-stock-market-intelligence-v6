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

    "HDFC Bank": ["hdfc bank"],
    "ICICI Bank": ["icici bank"],
    "SBI": ["state bank of india", "sbi"],

    "RVNL": ["rvnl"],
    "IRFC": ["irfc"],
    "RailTel": ["railtel"],
    "IRCTC": ["irctc"],

    "BEL": ["bharat electronics", "bel"],
    "HAL": ["hindustan aeronautics", "hal"],

    "NTPC": ["ntpc"],
    "Power Grid": ["powergrid"],

    "IREDA": ["ireda"],

    "Tata Motors": ["tata motors"],
    "TVS Motor": ["tvs motor"],

    "Tata Steel": ["tata steel"],
    "JSW Steel": ["jsw steel"],

    "Adani Ports": ["adani ports", "adani port"],

    "Infosys": ["infosys"],
    "TCS": ["tcs"],
    "Wipro": ["wipro"],

    "Sun Pharma": ["sun pharma"],
    "Dr Reddy": ["dr reddy"]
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
    "gains": 3,
    "rally": 3,
    "surges": 3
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


def save_history(history):
    with open("sector-history.json", "w") as f:
        json.dump(history, f, indent=2)


history = load_history()

stock_history = {
    "bullish": {},
    "risk": {}
}

response = requests.get(URL, timeout=30)
response.raise_for_status()

articles = response.json().get("articles", [])

processed_news = []
opportunities = []
risks = []

bullish_stocks = {}
risk_stocks = {}

stock_history = load_history()

if "stock_bullish" not in stock_history:
    stock_history["stock_bullish"] = {}

if "stock_risk" not in stock_history:
    stock_history["stock_risk"] = {}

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

for stock_name, keywords in STOCK_KEYWORDS.items():

    if any(
        keyword in lower
        for keyword in keywords
    ):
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

    bullish_stocks[stock] = (
        bullish_stocks.get(stock, 0)
        + positive_score
    )
            
        if stock:

    stock_history["stock_bullish"][stock] = (
        stock_history["stock_bullish"].get(stock, 0)
        + positive_score
    )
    
        opportunities.append({
            "headline": title,
            "sector": sector,
            "score": positive_score
        })

    if negative_score > 0:

        if sector != "General":

            history["risk"][sector] = (
                history["risk"].get(sector, 0)
                + negative_score
            )
            
    if stock:

    risk_stocks[stock] = (
        risk_stocks.get(stock, 0)
        + negative_score
    )
            
    if stock:

    stock_history["stock_risk"][stock] = (
        stock_history["stock_risk"].get(stock, 0)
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

save_history(stock_history)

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

all_sectors = set(
    list(history["bullish"].keys()) +
    list(history["risk"].keys())
)

for sector in all_sectors:

    if sector == "General":
        continue

    bullish_score = history["bullish"].get(
        sector,
        0
    )

    risk_score = history["risk"].get(
        sector,
        0
    )

    sector_health[sector] = (
        bullish_score - risk_score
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

top_emerging = top_health.copy()

top_bullish_stocks = [
    {
        "stock": k,
        "score": v
    }
    for k, v in sorted(
        bullish_stocks.items(),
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
        risk_stocks.items(),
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
        top_emerging[0]["sector"]
        if top_emerging else "None",

    "topBullishSectors":
        top_bullish,

    "topRiskSectors":
        top_risk,

    "topSectorHealth":
        top_health,

    "topEmergingThemes":
        top_emerging,
        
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

print("Version 6.2 Intelligence Engine Completed")
