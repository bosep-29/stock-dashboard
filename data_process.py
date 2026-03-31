import pandas as pd
import os

# Folder path
data_folder = "data"

# Loop through all CSV files
for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder, file)
        
        print(f"Processing {file}...")

        df = pd.read_csv(file_path)

        # ✅ Convert Date column
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

        # ✅ Convert numeric columns properly
        numeric_cols = ['Open', 'High', 'Low', 'Close', 'Volume']

        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        # ✅ Remove missing values
        df = df.dropna()

        # ✅ Sort by date
        df = df.sort_values(by='Date')

        # -------------------------------
        # 📊 FEATURE ENGINEERING
        # -------------------------------

        # ✅ Daily Return
        df['Daily Return'] = (df['Close'] - df['Open']) / df['Open']

        # ✅ 7-day Moving Average
        df['MA7'] = df['Close'].rolling(window=7).mean()

        # ✅ Volatility (⭐ extra feature)
        df['Volatility'] = df['Close'].rolling(window=7).std()

        # Save cleaned data back
        df.to_csv(file_path, index=False)

print("Data processing completed!")