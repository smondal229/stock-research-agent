import yfinance as yf


def get_stock_data(symbol: str):
    print(f"Fetching stock data for {symbol}")

    ticker = yf.Ticker(symbol)

    info = ticker.info
    print(f"Fetched stock data for {symbol}: {info.get('longName')}")
    return {
        "name": info.get("longName"),
        "symbol": symbol,
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "price": info.get("currentPrice"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "eps": info.get("trailingEps"),
        "dividend_yield": info.get("dividendYield")
    }
