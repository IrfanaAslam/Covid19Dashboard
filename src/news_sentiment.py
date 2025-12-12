# Fetch and analyze news sentiment

import feedparser
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from datetime import datetime
import re

analyzer = SentimentIntensityAnalyzer()

RSS_FEEDS = [
    "https://www.who.int/feeds/entity/csr/don/en/rss.xml",
    "https://www.cdc.gov/media/rss/media.xml",
    "https://feeds.bbci.co.uk/news/health/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
    "https://news.google.com/rss/search?q=covid&hl=en-US&gl=US&ceid=US:en",
    "https://www.reutersagency.com/feed/?best-sectors=health&post_type=best"
]

def clean_text(text):
    text = re.sub(r"<.*?>", "", str(text))
    return text.replace("\n", " ").strip()

def fetch_rss_news():
    all_news = []

    for feed_url in RSS_FEEDS:
        parsed = feedparser.parse(feed_url)

        for entry in parsed.entries[:10]:  # Limit per source
            title = clean_text(entry.get("title", ""))
            desc  = clean_text(entry.get("summary", ""))
            link  = entry.get("link", "")

            published = entry.get("published", None)
            try:
                pub_date = datetime(*entry.published_parsed[:6])
            except:
                pub_date = None

            full_text = f"{title}. {desc}"

            sentiment = analyzer.polarity_scores(full_text)
            label = (
                "Positive" if sentiment["compound"] > 0.1 else
                "Negative" if sentiment["compound"] < -0.1 else
                "Neutral"
            )

            all_news.append({
                "title": title,
                "description": desc,
                "url": link,
                "published": pub_date,
                "sentiment_score": sentiment["compound"],
                "sentiment_label": label,
                "source": parsed.feed.get("title", "Unknown Source")
            })

    return pd.DataFrame(all_news)
