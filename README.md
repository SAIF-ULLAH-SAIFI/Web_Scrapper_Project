# 🌐 Web Scraper & Data Viewer App (Flask + CSV + HTML/CSS)

This project is a simple yet powerful web-based application built using **Python (Flask)** that scrapes data from real websites and displays it in a clean UI. It includes scrapers for books, quotes, and e-commerce products.

---

## 🔧 Features

- ✅ **Books Scraper**  
  Scrapes book titles, prices, and availability from [books.toscrape.com](http://books.toscrape.com)

- ✅ **Quotes Scraper**  
  Extracts quotes, authors, and tags from [quotes.toscrape.com](http://quotes.toscrape.com)

- ✅ **E-Commerce Scraper**  
  Fetches product info (title, price, description) from a sample e-commerce site

- ✅ **CSV Storage**  
  All scraped data is saved into `.csv` files

- ✅ **Flask App**  
  A simple Flask web server reads CSVs and displays them using HTML templates

---

## 🗂️ Project Structure

WEB_SCRAPER_PROJECT/
│
├── app.py # Main Flask application
├── books_scraper.py # Book data scraper
├── quotes_scraper.py # Quotes data scraper
├── ecccom_scraper.py # E-commerce product scraper
├── books_data.csv # Scraped books data
├── quotes_data.csv # Scraped quotes
├── ecomm_products.csv # Scraped products
│
├── templates/ # HTML Templates
│ ├── index.html
│ ├── books.html
│ ├── quotes.html
│ └── jobs.html
│
└── static/
└── style.css # Basic styling


---

## ▶️ How to Run

1. **Install dependencies**

2. **Scrape data (optional, already included)**
python books_scraper.py
python quotes_scraper.py
python jobs_scraper.py

 
3. **Run the Flask App**
python app.py

4. **Open in browser**
http://127.0.0.1:5000/


## 📘 Technologies Used

- Python 3.x
- Flask
- BeautifulSoup (bs4)
- Requests
- HTML5, CSS3

---

## 🙋‍♂️ Author

**Saif Satti**  
Feel free to connect with me on [LinkedIn](https://www.linkedin.com/in/saif-ullah-saifi-3bb359359/)

---

## 📄 License

This project is open-source for learning and academic use.

