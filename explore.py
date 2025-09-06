import pandas as pd

file_path = "phishing.csv"

# Try reading with flexible options
try:
    df = pd.read_csv(file_path, on_bad_lines="skip")  # skip bad rows
    print("✅ Dataset loaded with default CSV reader")
except Exception as e:
    print("Default read_csv failed:", e)
    print("➡️ Trying with tab delimiter...")
    df = pd.read_csv(file_path, delimiter="\t", on_bad_lines="skip")

print("Shape:", df.shape)
print("First 5 rows:")
print(df.head())
print("Columns:")
print(df.columns.tolist())
