
import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_news():

    url = "https://feeds.bbci.co.uk/news/rss.xml"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.content,
            "xml"
        )

        news_list = []

        for item in soup.find_all("item"):

            title = item.title.text if item.title else "No Title"
            link = item.link.text if item.link else ""
            pub_date = item.pubDate.text if item.pubDate else "Not Available"

            news_list.append({
                "Headline": title,
                "Link": link,
                "Published Date": pub_date,
                "Source": "BBC News"
            })

        return pd.DataFrame(news_list)

    except requests.exceptions.RequestException as e:
        print("Network Error:", e)
        return pd.DataFrame()

    except Exception as e:
        print("Scraping Error:", e)
        return pd.DataFrame()
