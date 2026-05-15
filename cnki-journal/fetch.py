import requests
import os

if not os.path.exists("html_files"):
    os.mkdir("html_files")

url = "https://navi.cnki.net/knavi/journals/DZZW/papers/outline"

# request header
headers = {
}

data = {
    "pageIdx": 1, 
    "type": 2,
    "pcode": "CJFD,CCJD",
    "epub": 0,
}

print("setting POST request...")
response = requests.post(url, headers=headers, data=data)
response.encoding = response.apparent_encoding

try:
    html_content = brotli.decompress(response.content).decode("utf-8")
except:
    html_content = response.text


filename = "html_files/page_1.html"
with open(filename, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"request successfully, result restored into {filename}")
print(f"status code: {response.status_code}")
