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
