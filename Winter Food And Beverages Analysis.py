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
