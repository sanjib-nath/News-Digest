from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

# fetcher ----
NEWS_WINDOW_HOURS = 24

# ai --------
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
AI_MODEL = "gemini-3.1-flash-lite"
THINKING_LEVEL = "HIGH"

# mailer ------
SENDER_MAIL = os.environ.get("SENDER_MAIL")
RECIVER_MAIL = os.environ.get("RECIVER_MAIL")
SENDER_MAIL_PASSWORD = os.environ.get("SENDER_MAIL_PASSWORD")

# files ------
BASE_DIR = Path(__file__).resolve().parents[1]
SOURCE_FILE = os.path.join(BASE_DIR, "data", "sources.csv")
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'output')

RAW_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'raw_news.json')
SUMMIRSE_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'summrise_news.json')
MARKDOWN_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'markdown_news.md')
HTML_NEWS_OUTPUT_FILE = os.path.join(OUTPUT_FOLDER,'html_news.html')