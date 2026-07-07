from flask import Flask, render_template
import pandas as pd
import yfinance as yf
from news import get_news

app = Flask(__name__)

@app.route("/")
def home():

    df = pd.read_excel("portfolio.xlsx", engine="openpyxl")
    df.columns = df.columns.str.strip()

    company_names = []
    current_prices = []
    positive_news = []
    negative_news = []
    market_list = []

    for symbol in df["Symbol"]:

        stock = yf.Ticker(symbol)

        try:
            info = stock.info

            company_names.append(info.get("longName", symbol))

            price = stock.history(period="1d")["Close"].iloc[-1]
            current_prices.append(round(price, 2))

            positive, negative = get_news(symbol)
            positive_news.append(positive)
            negative_news.append(negative)

            if symbol.upper().endswith(".NS"):
                market_list.append("NSE")
            else:
                market_list.append("NASDAQ")

        except Exception as e:
            print(f"ERROR for {symbol}: {e}")

            company_names.append(symbol)
            current_prices.append(0)
            positive_news.append("No News")
            negative_news.append("No News")
            market_list.append("Unknown")

    df["Company Name"] = company_names
    df["Current Price"] = current_prices
    df["Positive News"] = positive_news
    df["Negative News"] = negative_news
    df["Market"] = market_list

    df["P/L"] = (
        (df["Current Price"] - df["Avg Price"])
        * df["Quantity"]
    )

    total_investment = (df["Avg Price"] * df["Quantity"]).sum()
    current_value = (df["Current Price"] * df["Quantity"]).sum()
    total_profit = current_value - total_investment

    data = df.to_dict(orient="records")

    return render_template(
        "index.html",
        data=data,
        total_investment=round(total_investment, 2),
        current_value=round(current_value, 2),
        total_profit=round(total_profit, 2),
    )

if __name__ == "__main__":
    app.run(debug=True)
