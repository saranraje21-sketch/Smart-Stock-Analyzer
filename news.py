import requests

API_KEY = "bb55de0a4a1247579d45f1fa55e75220"

def get_news(symbol):

    positive_news = "No Positive News"
    negative_news = "No Negative News"

    try:
        url = f"https://newsapi.org/v2/everything?q={symbol}&language=en&pageSize=5&apiKey={API_KEY}"

        response = requests.get(url)
        news = response.json()

        print(news)

        articles = news.get("articles", [])

        if len(articles) > 0:
            positive_news = articles[0]["title"]

        if len(articles) > 1:
            negative_news = articles[1]["title"]

    except Exception as e:
        print(e)
        positive_news = "No News"
        negative_news = "No News"

    return positive_news, negative_news
