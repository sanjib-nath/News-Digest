import csv, json, os
from datetime import datetime

from fetcher import get_news
from summarizer import summarise
from formatter import make_markdown, to_html
from config import SOURCE_FILE, OUTPUT_FOLDER
from mailer import send_mail


def main():

    # check if all the files exits or not
    if not os.path.isfile(SOURCE_FILE):
        print("Source file does not exist!")
        return

    now = datetime.now()
    out_folder = os.path.join(OUTPUT_FOLDER, now.strftime("%d-%m-%Y"))
    os.makedirs(out_folder, exist_ok=True)

    # collect the news from sources
    news = []
    with open(SOURCE_FILE, "r", encoding="utf-8", newline="") as file:
        for index, row in enumerate(csv.DictReader(file), start=1):
            try:
                source_news = get_news(row["url"], row["source"], row["category"])
                news.extend(source_news)
                print(f"[{index}] Successfully collected {row['category']} news from {row['source']}.")
            except Exception as error:
                print(f"[{index}] Unable to collect {row['category']} news from {row['source']}.")
                print(f"Error: {error}")

    if not news:
        print("No recent news was collected.")
        return

    news_json = {
        "title": "Last 24 hours' headlines from different areas!",
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "News": news,
    }

    # save the collected news 
    with open(os.path.join(out_folder, "raw_news.json"), "w", encoding="utf-8") as f:
        json.dump(news_json, f, indent=4)

    # summarise the news
    try:
        summarized_news = summarise(news_json)
        print("Successfully summarized the news.")
        with open(os.path.join(out_folder, "summarise_news.json"), "w", encoding="utf-8") as file:
            json.dump(summarized_news, file, indent=4)
    except Exception as e:
        print("Unable to summarize the news.")
        print(f"Error: {e}")
        return

    # convert the summarise news to .md file and then .html file
    try:
        markdown_news = make_markdown(summarized_news)
        with open(os.path.join(out_folder, "digest.md"), "w", encoding="utf-8") as file:
            file.write(markdown_news)
        print("Successfully created digest.md.")
    except Exception as e:
        print("Unable to convert the news to .md file.")
        print(f"Error: {e}")
        return

    try:
        html_digest = to_html(markdown_news)
        with open(os.path.join(out_folder, "digest.html"), "w", encoding="utf-8") as file:
            file.write(html_digest)
        print("Successfully created digest.html.")
    except Exception as e:
        print("Unable to convert the news to HTML.")
        print(f"Error: {e}")
        return

    # finally send the mail
    try:
        send_mail(summarized_news["meta_data"]["subject_line"], html_digest)
        print("Successfully send the mail.")
    except Exception as e:
        print("Unable to send the mail.")
        print(e)
        return

if __name__ == "__main__":
    main()