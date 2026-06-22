import pandas as pd
import json

# Load the file (update the path to your actual file location)
with open(r"C:\Users\Swati\OneDrive\Desktop\youtube dataset project\dataset_youtube-scraper_2025-05-28_16-53-09-643.json","r", encoding="utf-8-sig") as f:
    data = json.load(f)

# Flatten the JSON into a table
df = pd.json_normalize(data, sep="_")

# Convert any lists into strings so Excel doesn't break
for col in df.columns:
    df[col] = df[col].apply(lambda x: ', '.join(map(str, x)) if isinstance(x, list) else x)

# Export to Excel
df.to_excel("youtube_data_clean.xlsx", index=False)

print("Success! Excel file created.")
