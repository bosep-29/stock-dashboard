from fastapi import FastAPI, HTTPException
import pandas as pd
import os
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FOLDER = "data"

# ✅ Helper function to load data
def load_data(symbol: str):
    file_path = os.path.join(DATA_FOLDER, f"{symbol.lower()}.csv")
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Company not found")
    
    df = pd.read_csv(file_path)
    return df

# -------------------------------
# ✅ ROOT
# -------------------------------
@app.get("/")
def home():
    return {"message": "Stock Dashboard API is running"}

# -------------------------------
# ✅ /companies
# -------------------------------
@app.get("/companies")
def get_companies():
    files = os.listdir(DATA_FOLDER)
    companies = [file.replace(".csv", "").upper() for file in files]
    return companies

# -------------------------------
# ✅ /data/{symbol}
# -------------------------------
@app.get("/data/{symbol}")
def get_stock_data(symbol: str):
    df = load_data(symbol)

    # Convert Date to string (important for JSON)
    df['Date'] = df['Date'].astype(str)

    return df.tail(30).to_dict(orient="records")

# -------------------------------
# ✅ /summary/{symbol}
# -------------------------------
@app.get("/summary/{symbol}")
def get_summary(symbol: str):
    df = load_data(symbol)

    return {
        "52_week_high": float(df['Close'].max()),
        "52_week_low": float(df['Close'].min()),
        "average_close": float(df['Close'].mean())
    }

# -------------------------------
# ⭐ BONUS: /compare
# -------------------------------
@app.get("/compare")
def compare(symbol1: str, symbol2: str):
    df1 = load_data(symbol1)
    df2 = load_data(symbol2)

    return {
        symbol1.upper(): df1['Close'].tail(30).tolist(),
        symbol2.upper(): df2['Close'].tail(30).tolist()
    }