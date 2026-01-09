import requests
import pandas as pd

# Use the reports endpoint instead of the general api.php
url = "https://www.animenewsnetwork.com/encyclopedia/reports.xml?id=155&type=anime&nlist=50"
#send the request to the server
response = requests.get(url)

# 3. Read XML directly into a DataFrame
# We tell pandas to look for the 'item' tag, which represents each row
df = pd.read_xml(response.content, xpath=".//item")

#print(df.head())

# Select only the core columns
df_clean = df[['name', 'type', 'vintage']].copy()

# Rename for clarity
df_clean = df_clean.rename(columns={'vintage': 'release_date'})

#print(df_clean.head())

# Filtering for titles releasing in 2026
future_anime = df_clean[df_clean['release_date'].str.contains("2026", na=False)]
print(future_anime)

df_clean.to_csv('anime_list.csv', index=False)