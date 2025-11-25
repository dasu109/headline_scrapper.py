import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com"
print(f"[+] Fetching: {url}")

response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.select(".titleline a")

if not headlines:
    print("[-] No headlines found.")
else:
    for h in headlines[:10]:
        print("•", h.text)
