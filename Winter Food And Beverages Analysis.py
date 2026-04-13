# Import All Libaries

import pandas as pd
import numpy as  np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Dataset 
df = pd.read_csv("Winter_Food_and_Beverages.csv")
print(df)

# EDA (Exploratory Data Analysis)
print("Shape :", df.shape)
df.info()

# Checking Missing Value
df.isnull().sum()

# Fill the Missing Value by Fillna
df["Calories"].fillna(df["Calories"].mean())

df["Rating"].fillna(df["Rating"].mean())

# Descritive Statstics
df.describe()

# Data Visualization Start

# Item's Popularity Score in 2025 Bar
sns.barplot(x="Item", y="Popularity_Score", data=df, color="#83F09E")
plt.title("Item's Popularity Score in 2025")
plt.xticks(rotation=90)

# Type Categories Plot
sns.countplot(x="Type", data=df, color="#F399E1")
plt.title("Type Categories")
plt.grid(True)
plt.tight_layout()
plt.show()

# Rating Count on Origin Plot
sns.barplot(x="Origin", y="Rating", data=df, color="#99ECF3")
plt.tight_layout()
plt.title("Rating Count on Origin")
plt.grid(True)
plt.xticks(rotation=90)