from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

def fake_scrape(case_type, case_number, filing_year):
    return {
        "parties": "A vs B",
        "filing_date": f"{filing_year}-01-15",
        "next_hearing": "2025-08-20",
        "order_link": "https://example.com/latest_order.pdf"
    }

def log_to_db(case_type, case_number, filing_year, response):
    conn = sqlite3.connect('court_data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS queries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_type TEXT,
        case_number TEXT,
        filing_year TEXT,
        response TEXT,
        timestamp TEXT
    )''')
    c.execute("INSERT INTO queries (case_type, case_number, filing_year, response, timestamp) VALUES (?, ?, ?, ?, ?)",
              (case_type, case_number, filing_year, str(response), datetime.now().isoformat()))
    conn.commit()
    conn.close()

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    filing_year = request.form['filing_year']

    result = fake_scrape(case_type, case_number, filing_year)
    log_to_db(case_type, case_number, filing_year, result)

    return render_template('result.html',
        parties=result['parties'],
        filing_date=result['filing_date'],
        next_hearing=result['next_hearing'],
        order_link=result['order_link']
    )

if __name__ == "__main__":
    app.run(debug=True)
