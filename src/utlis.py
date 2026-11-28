from bs4 import BeautifulSoup

def html_cleaner(html):
    soup = BeautifulSoup(html, "html.parser")
    paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    return " ".join(paragraphs)

def combine_lists(list1, list2):
    for item in list2:
        list1.append(item)
    return list1
