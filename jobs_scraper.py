import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://pk.indeed.com/jobs?q=python+developer"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

job_cards = soup.find_all('a', class_='tapItem')
data = []

for job in job_cards:
    title = job.find('h2', class_='jobTitle')
    company = job.find('span', class_='companyName')
    location = job.find('div', class_='companyLocation')

    if title and company and location:
        data.append({
            "Job Title": title.text.strip(),
            "Company": company.text.strip(),
            "Location": location.text.strip()
        })

df = pd.DataFrame(data)
df.to_csv("indeed_jobs.csv", index=False)
print("✅ Scraped and saved to indeed_jobs.csv")
