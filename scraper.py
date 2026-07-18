import requests
from bs4 import BeautifulSoup


def yc_scrapper():
    response = requests.get("https://news.ycombinator.com/")
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all(name="span", class_="titleline")
    scores = soup.find_all(name="span", class_="score")

    results = []
    for i, article in enumerate(articles):
        results.append({
            "title": article.getText(),
            "link": article.find(name="a").get("href"),
            "upvotes": int(scores[i].getText().split()[0]) if i < len(scores) else None
        })
    return results
