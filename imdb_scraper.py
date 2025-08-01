import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.imdb.com/chart/top"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

movies = soup.select('tbody.lister-list tr')
data = []

for movie in movies:
    title_column = movie.find('td', class_='titleColumn')
    title = title_column.a.text.strip()
    year = title_column.span.text.strip('()')
    rating = movie.find('td', class_='ratingColumn imdbRating').strong.text.strip()

    data.append({
        "Title": title,
        "Year": year,
        "Rating": rating
    })

df = pd.DataFrame(data)
df.to_csv("imdb_top250.csv", index=False)
print("✅ Scraped and saved to imdb_top250.csv")
