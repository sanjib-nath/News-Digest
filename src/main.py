import os, csv, json
from pathlib import Path
from datetime import datetime

from fetcher import get_news
from summarizer import summarise

BASE_DIR = Path(__file__).resolve().parents[1]
SOURCE_FILE = os.path.join(BASE_DIR, "data", "sources.csv")
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'output')


RAW_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'raw_news.json')
SUMMIRSE_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'summrise_news.json')

def main():

    # check if all the files exits or not
    if not os.path.isfile(SOURCE_FILE):
        print("Source file does not exist!")
        return

    if not os.path.isdir(OUTPUT_FOLDER):
        os.mkdir(OUTPUT_FOLDER)

    # load the csv file
    with open(SOURCE_FILE, "r") as file:
        data = csv.DictReader(file)

        i = 1
        news = []
        for row in data:
            try:
                n = get_news(row['link'], row['source'], row['category'])
                news.extend(n)
                print(f"[{i}] Successfully collected {row['category']} news form {row['source']}.")
            except Exception as e:
                print(f"[{i}] Unable to collet {row['category']} news form {row['source']}.")
                print(f"Error: {e}")
            i += 1

        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        news_json = {
            'title': "Last 24 hours' headlines from different areas!",
            'date': current_time.split(' ')[0],
            "time": current_time.split(' ')[1],
            "News": news

        }

        with open(RAW_NEWS_OUTPUT_FILE, "w") as f:
            json.dump(news_json, f)


        # Summarise the news and store in output/summarise_news.json 
        sum_news = summarise()

        with open(SUMMIRSE_NEWS_OUTPUT_FILE, "w") as fe:
            json.dump(sum_news, fe)


if __name__ == '__main__':
    main()