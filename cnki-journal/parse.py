from bs4 import BeautifulSoup
import pandas as pd


file_path = "response_files/page_1.html"
with open(file_path, "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, "html.parser")
article_list = []

for item in soup.select("dd.row.clearfix"):
    a_tag = item.select_one("span.name a")
    title = a_tag.get_text(strip=True) if a_tag else ""
    url = a_tag["href"] if a_tag else ""

    author_tag = item.select_one("span.author")
    author = author_tag.get_text(strip=True) if author_tag else ""

    time_tag = item.select_one("span.company")
    publish_time = time_tag["title"] if time_tag else ""

    article_list.append(
        {"标题": title, "作者": author, "发表时间": publish_time, "文章链接": url}
    )


df = pd.DataFrame(article_list)
df.to_csv("parse_files/期刊文章列表.csv", index=False, encoding="utf-8-sig")

print(f" parse successfully, total: {len(article_list)} pieces of data")
print(" result saved into parse_files/期刊文章列表.csv")
