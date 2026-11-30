# formate the json to a senable mail
import json, markdown

def make_markdown(data):

    meta_data = data["meta_data"]
    beats = data["beats"]

    emojis = {}
    for beat in beats:
        emojis[beat["category"]] = beat["emoji"]
    
    
    markdown = []

    # main headings ------
    markdown.append("# 📰 YOUR DAILY BRIEFING")
    markdown.append(f"**{meta_data["day"].title()}, {meta_data["date"]}** • Curated from {meta_data['total_sources']} trusted sources")

    # top 3 -------
    markdown.append("## ⚡THE 30-SECOND TOP 3")
    for news in data["top_3"]:
        markdown.append(f"* {emojis[news["category"]]} **{news["category"]}**: {news["takeaway"]} - [{news["source"]}]({news["url"]})")

    # deep drive ---
    markdown.append("## 🔍 TODAY'S DEEP DIVES")
    for i, dd in enumerate(data["deep_dives"]):
        markdown.append(
            f"### {i + 1}. {dd['headline']}\n\n"
            f"`{dd['category'].upper()}` • {dd['source']}\n\n"
            f"* **What happened:** {dd['what_happened']}\n"
            f"* **Why it matters:** {dd['why_it_matters']}\n\n"
            f"[Read full article →]({dd['url']})"
        )

    # beats ----
    markdown.append(f"## 🗂️ THE {len(beats)}-BEAT BRIEFING")
    for beat in beats:
        markdown.append(f"### {beat["emoji"]} {beat["category"]} ({', '.join(beat['sources_included'])})")

        for f in beat["featured"]:
            markdown.append(
                f"* [{f["headline"]}]({f["url"]})\n"
                f"{f["summary"]}\n"
            )

        if beat["quick_hits"]:
            markdown.append("Quick-Hits:\n")
            for q in beat["quick_hits"]:
                markdown.append(f"* [{q["headline"]}]({q["url"]})\n")


    return "\n\n".join(markdown)

def to_html(md_text):
    body = markdown.markdown(md_text, extensions=["extra"])
    return (
        '<div style="font-family:Arial,sans-serif;max-width:640px;'
        f'margin:auto;line-height:1.5">{body}</div>'
    )


