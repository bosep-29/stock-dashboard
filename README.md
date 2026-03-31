# 📊 Stock Data Intelligence Dashboard

## 🚀 Overview
This project is a mini financial data platform that collects, processes, and visualizes stock market data.

It demonstrates data handling, API development, and frontend visualization using real-world stock data.

---

## 🛠 Tech Stack
- Python (FastAPI)
- Pandas, NumPy
- yFinance API
- Chart.js (Frontend)

---

## 📂 Features

### 📊 Data Processing
- Cleaned real stock data
- Daily Return calculation
- 7-day Moving Average (MA7)
- Volatility (custom metric)

### 🔗 API Endpoints
- `/companies` → List all available stocks
- `/data/{symbol}` → Last 30 trading days stock data
- `/summary/{symbol}` → 52-week high, low, average close
- `/compare` → Compare two stocks

### 📈 Visualization
- Interactive stock price chart
- Moving average trend line
- Summary insights panel
- Stock comparison feature

---

## ▶️ How to Run

bash--
pip install -r requirements.txt
uvicorn app:app --reload



Open `index.html` in your browser to view the dashboard.

---

## 💡 Insights
- Moving average helps identify trends
- Volatility shows stock risk levels
- Last 30 trading days used for recent analysis

---

## 👩‍💻 Author
Priyanka Bose

