import os
import requests

from dotenv import load_dotenv

load_dotenv()


def get_news(company_name: str):

    api_key = os.getenv("NEWS_API_KEY")
    print(f"Fetching news for {company_name}")

    response = requests.get(
        "https://newsapi.org/v2/everything",
        params={
            "q": company_name,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 10,
            "apiKey": api_key
        }
    )

    articles = response.json().get(
        "articles",
        []
    )
    print(f"Found articles for {company_name}: {len(articles)}")
    return [
        {
            "title": article["title"],
            "source": article["source"]["name"],
            "url": article["url"]
        }
        for article in articles
    ]
