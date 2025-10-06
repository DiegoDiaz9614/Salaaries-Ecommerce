# Ecommerce Purchases Exercise

import pandas as pd

# Import the CSV file
ecom = pd.read_csv('Ecommerce Purchases.csv')

# Check the head of the DataFrame
print(ecom.head())

# How many rows and columns are there?
print(ecom.shape)

# What is the average Purchase Price?
print(ecom['Purchase Price'].mean())

# What were the highest and lowest purchase prices?
print(ecom['Purchase Price'].max())
print(ecom['Purchase Price'].min())

# How many people have English 'en' as their Language of choice on the website?
print(len(ecom[ecom['Language'] == 'en']))

# How many people have the job title of "Lawyer"?
print(len(ecom[ecom['Job'] == 'Lawyer']))

# How many people made the purchase during the AM and PM?
print(ecom['AM or PM'].value_counts())

# What are the 5 most common Job Titles?
print(ecom['Job'].value_counts().head(5))

# Someone made a purchase that came from Lot: "90 WT", what was the Purchase Price for this transaction?
print(ecom[ecom['Lot'] == '90 WT']['Purchase Price'])

# What is the email of the person with the following Credit Card Number: 4926535242672853
print(ecom[ecom['Credit Card'] == 4926535242672853]['Email'])

# How many people have American Express as their Credit Card Provider *and* made a purchase above $95?
print(len(ecom[(ecom['CC Provider'] == 'American Express') & (ecom['Purchase Price'] > 95)]))

# How many people have a credit card that expires in 2025?
print(len(ecom[ecom['CC Exp Date'].apply(lambda x: x.split('/')[1]) == '25']))

# What are the top 5 most popular email providers/hosts
print(ecom['Email'].apply(lambda x: x.split('@')[1]).value_counts().head(5))
