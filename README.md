# 📰 News Digest

A simple tool that collects the day's news from RSS feeds, asks Google Gemini to pick and summarize the best stories, and emails you a clean daily briefing.

Set it up once, schedule it, and a short digest lands in your inbox every day.

## What it does

1. **Collects** news from the RSS feeds you list in `data/sources.csv` (only stories from the last 24 hours).
2. **Summarizes** everything with Gemini. It scores each story, ranks them, and writes short summaries.
3. **Formats** the result into a readable email.
4. **Sends** the email to you.

## What the email looks like

- **The 30-second Top 3**: the three biggest stories of the day, one line each
- **Deep dives**: two stories explained with *what happened* and *why it matters*
- **The 6-beat briefing**: one section per category, each with featured stories and a list of quick hits

The six categories are **International**, **India**, **Assam & Northeast**, **Science**, **Tech**, and **Anime**.

Every story has a link, so you can read the full article if something catches your eye.

## Project structure

```
News-Digest/
├── data/
│   ├── sources.csv      # the RSS feeds to read
│   └── prompt.md        # instructions given to Gemini
├── src/
│   ├── main.py          # run this file
│   ├── config.py        # settings 
│   ├── fetcher.py       # reads RSS feeds
│   ├── summarizer.py    # talks to Gemini
│   ├── formatter.py     # turns the summary into Markdown and HTML
│   ├── mailer.py        # sends the email
│   └── utlis.py         # small helper functions
├── output/              # created automatically when you run it
├── .env                 # your private keys (you create this, never share it)
├── LICENSE
└── README.md
```

## Download and install

```bash
git clone https://github.com/sanjib-nath/News-Digest.git
cd News-Digest

python -m venv myenv
# Windows:
myenv\Scripts\activate
# Mac / Linux:
source myenv/bin/activate

pip install feedparser python-dotenv beautifulsoup4 markdown google-genai
```
### Run it

From the main project folder:

```bash
python src/main.py
```

You will see progress messages as each feed is read, the news is summarized, and the email is sent. If one feed fails, it is skipped and the rest carry on.

## Where the files go

Each run creates a folder named with today's date, like `output/01-12-2026/`:

| File | What it is |
| --- | --- |
| `raw_news.json` | Every story collected from your feeds |
| `summarise_news.json` | Gemini's ranked and summarized result |
| `digest.md` | The digest as Markdown |
| `digest.html` | The digest as the HTML email |

## License

Released under the [MIT License](LICENSE).
