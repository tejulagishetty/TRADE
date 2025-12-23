# Trade Opportunities API

A FastAPI-based service that analyzes Indian market sectors and returns
AI-generated trade opportunity insights in structured Markdown format.

---

## 📌 Features

- Sector-based market analysis for India
- AI-powered insights using Google Gemini
- Live market data via web search
- Markdown-formatted reports
- JWT authentication
- Rate limiting to prevent abuse
- In-memory storage (no database)
- Input validation and error handling

---

## 🗂 Project Structure

TRADE-API/
├── app/
│   ├── main.py
│   ├── auth.py
│   ├── rate_limit.py
│   ├── models.py
│   ├── services/
│   │   ├── search.py
│   │   ├── gemini.py
│   │   └── report.py
│   └── utils/
│       └── security.py
├── requirements.txt
└── README.md


---

## ⚙️ Tech Stack

- **FastAPI**
- **Google Gemini API**
- **DuckDuckGo Search**
- **JWT Authentication**
- **SlowAPI (Rate Limiting)**
- **Python 3.9+**

---

## 🔐 Security

- JWT-based authentication
- Rate limiting per IP
- Input validation (allowed sectors only)
- Secrets managed via environment variables
- No database or persistent storage

---

## 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd trade_api
pip install -r requirements.txt

