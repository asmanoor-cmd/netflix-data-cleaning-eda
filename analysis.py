print('welcome to python data analysis')
import pandas as pd 
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
print('libraries imported successfully')



df = pd.read_csv('netflix_titles.csv')
print(df.head())
print(df.shape)
df.info()



print("\n--- Content Type Distribution---")
print(df["type"].value_counts())

# missing valus
print("\n-----missing values")
print(df.isnull().sum())

missing_percentage = (df.isnull().sum()/len(df))*100

print("\n---- percnetage ")
print(missing_percentage)

# Fill missing values

df['director'] = df['director'].fillna('Unknown')

df['cast'] = df['cast'].fillna('Unknown')

# Verify Missing Values After Cleaning

print("\n--- After Cleaning ---")

print(df.isnull().sum())

# rating cleaning
rating_mode=df['rating'].mode()[0]
df['rating']=df['rating'].fillna(rating_mode)

print('\n--rating after cleaning--')
print(df['rating'].isnull().sum())

# verify missing value
print('\n---rating after cleaning---')
print(df.isnull().sum())

# country cleanning
print(df['country'].value_counts().head(10))

# filling missing values
df['country'] = df['country'].fillna('Unknown')

print(df.isnull().sum())

# checking date
date_mode = df['date_added'].mode()[0]

df['date_added'] = df['date_added'].fillna(date_mode)

print('\n--- Date Added After Cleaning ---')
print(df['date_added'].isnull().sum())

# duration

print(df['duration'].value_counts().head(10))

# Filling Missing Duration

df['duration'] = df['duration'].fillna('Unknown')

print("\n--- Duration After Cleaning ---")
print(df['duration'].isnull().sum())
# Save Cleaned Dataset

df.to_csv('netflix_cleaned.csv', index=False)

print("\nCleaned Dataset Saved Successfully!")

df=pd.read_csv('netflix_cleaned.csv')
print('\n---cleaned dataset---')
print(df.shape)
print(df.info())

# Movies vs TV Shows

print("\n--- Movies vs TV Shows ---")

print(df['type'].value_counts())

os.makedirs("images", exist_ok=True)
df = pd.read_csv("netflix_cleaned.csv")

# 1. Movies vs TV Shows
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows on Netflix")
plt.tight_layout()
plt.savefig("images/movies_vs_tv.png", dpi=300)
plt.close()

# 2. Top 10 Countries
top_countries = df["country"].value_counts().head(10)
plt.figure(figsize=(8, 5))
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Countries by Title Count")
plt.xlabel("Count")
plt.tight_layout()
plt.savefig("images/top_countries.png", dpi=300)
plt.close()

# 3. Releases by Year
yearly = df["release_year"].value_counts().sort_index().tail(15)
plt.figure(figsize=(8, 4))
plt.plot(yearly.index, yearly.values, marker="o")
plt.title("Netflix Titles by Release Year (Last 15 Years)")
plt.xlabel("Release Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("images/releases_by_year.png", dpi=300)
plt.close()

print("Charts saved in images/ folder!")