from bs4 import BeautifulSoup

def html_cleaner(html):
    soup = BeautifulSoup(html, "html.parser")
    paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    return " ".join(paragraphs)