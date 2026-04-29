import pandas as pd
import os

print("🚀 Script started...")

def clean_sales_data(input_path, output_path):
    print("📂 Loading file:", input_path)

    # Load dataset
    try:
        df = pd.read_csv(input_path)
    except UnicodeDecodeError:
        # Some CSVs (incl. this repo's sample) aren't UTF-8 encoded.
        df = pd.read_csv(input_path, encoding="latin1")
    print("Initial Shape:", df.shape)

    # Remove duplicates
    df = df.drop_duplicates()

    # Drop missing values (only critical ones)
    df = df.dropna(subset=['Order ID', 'Order Date', 'Sales', 'Profit'])

    # Fix date column
    df['Order Date'] = df['Order Date'].astype(str).str.split(' - ').str[0]
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

    df = df.dropna(subset=['Order Date'])

    # Feature engineering
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month

    # Numeric conversion
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')

    df = df.dropna(subset=['Sales', 'Profit'])

    print("Final Shape:", df.shape)

    # Ensure output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save file
    df.to_csv(output_path, index=False)
    print("✅ File saved at:", output_path)


# 🔥 THIS PART IS CRITICAL
if __name__ == "__main__":
    # Prefer the canonical filename if present, otherwise fall back to the sample name in this repo.
    input_path = "data/raw/superstore.csv"
    if not os.path.exists(input_path):
        input_path = "data/raw/Sample - Superstore.csv"

    clean_sales_data(
        input_path,
        "data/processed/cleaned_sales_data.csv"
    )