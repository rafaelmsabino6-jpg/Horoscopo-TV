import requests
from bs4 import BeautifulSoup
import datetime

url = "https://www.tribunapr.com.br/horoscopo/aquario/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

titulo = soup.find("h1").text.strip()
descricao = soup.find("div", class_="entry-content").text.strip().split("\n")[0]

rss = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
<title>Horóscopo de Aquário - Tribuna do Paraná</title>
<link>{url}</link>
<description>Atualizado automaticamente todos os dias</description>
<lastBuildDate>{datetime.datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')}</lastBuildDate>
<item>
<title>{titulo}</title>
<link>{url}</link>
<description>{descricao}</description>
<pubDate>{datetime.datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')}</pubDate>
</item>
</channel>
</rss>"""

with open("horoscopo_aquario.xml", "w", encoding="utf-8") as f:
    f.write(rss)
