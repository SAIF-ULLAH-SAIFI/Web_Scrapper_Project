from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/books')
def books():
    data = pd.read_csv('books_data.csv')
    return render_template('books.html', books=data.to_dict(orient='records'))

@app.route('/quotes')
def quotes():
    data = pd.read_csv('quotes_data.csv')
    return render_template('quotes.html', quotes=data.to_dict(orient='records'))

@app.route('/jobs')
def jobs():
    data = pd.read_csv('indeed_jobs.csv')
    return render_template('jobs.html', jobs=data.to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True)
