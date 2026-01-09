import requests

#define the url
url ="https://dogapi.dog/api/v2/breeds"

#send the request to the server
response = requests.get(url)

#parse the json response/Converting the response to a Python dictionary
data = response.json()

# Printing the result to see what we got
#print(data)

import pandas as pd

# Extracting breed information
breeds = data['data']

# Creating the DataFrame
#df = pd.DataFrame(breeds)
#print(df.head())

#Using JSON normalization instead of DataFrame constructor
df = pd.json_normalize(breeds)

# This creates columns like 'id', 'type', 'attributes.name', and 'attributes.description'
#print(df[['id', 'attributes.name']].head())

# Let's rename the columns to make them easier to work with
df = df.rename(columns={
    'attributes.name': 'name',
    'attributes.description': 'description',
    'attributes.life.max': 'max_life',
    'attributes.life.min': 'min_life'
})

# Keep only the columns we care about
df = df[['name', 'max_life', 'min_life', 'description']]

# 1. Filter for long-lived dogs and only keep the 'name' column
long_lived_dogs = df.loc[df['max_life'] > 20, 'name']

# 2. Save the ENTIRE clean dataframe to a CSV for later use
df.to_csv('dog_breeds_data.csv', index=False)

print("Saved! Here are some long-lived breeds:")
print(long_lived_dogs.head())
