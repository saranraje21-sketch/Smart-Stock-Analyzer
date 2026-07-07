import yfinance as yf

def get_price(symbol):

    if symbol == "RELIANCE":
        ticker = "RELIANCE.NS"
    elif symbol == "INFY":
        ticker = "INFY.NS"
    elif symbol == "AAPL":
        ticker = "AAPL"
    else:
        return 0

    stock = yf.Ticker(ticker)
    return round(stock.history(period="1d")["Close"].iloc[-1], 2)
