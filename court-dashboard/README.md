# Court Data Fetcher

A simple **Flask-based web application** to search and display mock court case details.  
This project was created as part of an internship task.

---

## 📌 Features
- Search court cases by **Case Type**, **Case Number**, and **Filing Year**.
- Displays:
  - Parties involved
  - Filing date
  - Next hearing date
  - Link to latest order (PDF)
- Clean and responsive HTML templates.
- Easy to run locally.

---

## 📂 Project Structure
```
court-dashboard/
│
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
└── templates/              # HTML templates
    ├── index.html           # Search form
    └── result.html          # Result display
```

---

## ⚙️ Requirements
- Python 3.7 or higher
- Flask

---

## 🚀 Installation & Running
1. **Clone or Download** this repository.
2. Open a terminal/PowerShell in the project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

---

## 🖼️ Screenshots

### Search Page
![Search Page](screenshots/search.png)

### Result Page
![Result Page](screenshots/result.png)

---

## 📝 Notes
- This app currently uses **sample/mock data** for demonstration purposes.
- No live court database is connected.

---

## 👤 Author
**Deepesh Atmaram Nilkar**
