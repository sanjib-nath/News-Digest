from bs4 import BeautifulSoup

def html_cleaner(html):
    if not html:
        return ""
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)
    return " ".join(text.split())

def combine_lists(list1, list2):
    for item in list2:
        list1.append(item)
    return list1
