# ================================
# ZOMATO DATA ANALYSIS PROJECT
# ================================

# Importing required libraries
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------
# 1. Loading the Dataset
# --------------------------------
df = pd.read_csv("Zomato data .csv", encoding_errors='ignore')

# Display basic information about dataset
print(df.head())          # First 5 rows
print(df.columns)         # Column names
print(df.shape)           # Number of rows and columns
print(df.isnull().sum())  # Missing values in each column


# --------------------------------
# 2. Cleaning the 'rate' Column
# --------------------------------
# Ratings are in format like "4.1/5"
# We extract only the numeric part before "/"

def handle_value(value):
    s = str(value).split('/')  # Split at "/"
    value = s[0]               # Take first part (rating)
    return value

df['rate'] = df['rate'].apply(handle_value)

print(df['rate'])  # Check cleaned ratings


# --------------------------------
# 3. Count of Restaurant Types
# --------------------------------
plt.figure(figsize=(8,5))

# Countplot to see how many restaurants belong to each type
sns.countplot(
    x=df['listed_in(type)'],
    hue=df['listed_in(type)'],
    palette=['red','green','yellow','blue'],
    data=df,
    legend=True
)

plt.xlabel('Types of Restaurant')
plt.title("Number of Restaurants Analysis")
plt.show()


# --------------------------------
# 4. Total Votes by Restaurant Type
# --------------------------------
plt.figure(figsize=(8,5))

# Grouping data by restaurant type and summing votes
grouped_data = df.groupby('listed_in(type)')['votes'].sum()

# Converting into DataFrame
result = pd.DataFrame({'votes': grouped_data})

# Line plot for visualization
plt.plot(result, marker='o', c='red')

plt.xlabel('Types of Restaurant')
plt.ylabel('Votes')
plt.title('Restaurant vs Votes Analysis')
plt.show()


# --------------------------------
# 5. Ratings Distribution
# --------------------------------
plt.figure(figsize=(8,5))

# Histogram to see distribution of ratings
plt.hist(df['rate'], bins=5, edgecolor='black')

plt.xlabel('Ratings')
plt.title('Ratings Given to Restaurants')
plt.show()


# --------------------------------
# 6. Spending Amount Analysis
# --------------------------------
plt.figure(figsize=(8,5))

# Countplot for approximate cost for two people
sns.countplot(
    x=df['approx_cost(for two people)'],
    hue=df['approx_cost(for two people)'],
    palette=['red','green','yellow','blue'],
    data=df,
    legend=False
)

plt.xlabel('Amount')
plt.title("Spending Amount Analysis")
plt.show()


# --------------------------------
# 7. Online vs Offline Rating Comparison
# --------------------------------
plt.figure(figsize=(8,5))

# Boxplot to compare ratings based on online order availability
sns.boxplot(
    x='online_order',
    y='rate',
    hue='online_order',
    palette=['yellow','red'],
    data=df,
    legend=False
)

plt.title("Online vs Offline Rating Comparison")
plt.show()


# --------------------------------
# 8. Heatmap: Restaurant Type vs Online Orders
# --------------------------------

# Creating pivot table
data = df.pivot_table(
    index='listed_in(type)',
    columns='online_order',
    aggfunc='size',
    fill_value=0
)

plt.figure(figsize=(8,5))

# Heatmap visualization
sns.heatmap(data, annot=True, cmap='YlGnBu')

plt.title("Restaurant Type vs Online Orders")
plt.xlabel("Online Orders")
plt.ylabel("Restaurant Types")
plt.show()
