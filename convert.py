import pandas as pd
from scipy.io import arff

# Load the ARFF file (must be in the same folder as this script)
data, meta = arff.loadarff("Training Dataset.arff")

# Convert to DataFrame
df = pd.DataFrame(data)

# Save as CSV for easier use later
df.to_csv("phishing.csv", index=False)

print("✅ ARFF file converted to phishing.csv")
print(df.head())

