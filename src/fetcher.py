import feedparser
from datetime import datetime, timedelta, timezone

from utlis import html_cleaner
from config import *

def get_news(url, source_name, category, news_window_hours = NEWS_WINDOW_HOURS):
    """Return a list of json of all news form a source"""

    feed = feedparser.parse(url)
    if feed.bozo:
        raise feed.bozo_exception

    cutoff = datetime.now(timezone.utc) - timedelta(hours=news_window_hours)
    news = []

    for entry in feed.entries:
        pub_time = entry.get("published_parsed") or entry.get("updated_parsed")
        if not pub_time:
            continue

        pub_datetime = datetime(*pub_time[:6], tzinfo=timezone.utc)

        if pub_datetime >= cutoff:
            json = {
                'source': source_name,
                'category': category,
                'title': entry.title,
                'link': entry.link,
                'summary': html_cleaner(entry.summary)
            }

            news.append(json)

    return news

