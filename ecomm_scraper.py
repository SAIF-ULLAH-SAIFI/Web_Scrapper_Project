import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

products = soup.select('.thumbnail')
data = []

for product in products:
    name = product.select_one('.title').get_text(strip=True)
    price = product.select_one('.price').get_text(strip=True)
    description = product.select_one('.description').get_text(strip=True)
    link = "https://webscraper.io" + product.select_one('.title')['href']

    data.append({
        "Name": name,
        "Price": price,
        "Description": description,
        "Link": link
    })

df = pd.DataFrame(data)
df.to_csv("ecomm_products.csv", index=False)
print("✅ Scraped and saved to ecomm_products.csv")
