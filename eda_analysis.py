
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# ==========================================
# RESEARCH QUESTIONS
# ==========================================

print("\n========== RESEARCH QUESTIONS ==========")

questions = [
    "1. What is the average price of books?",
    "2. Which book rating occurs most frequently?",
    "3. Is there a relationship between book price and rating?",
    "4. Are there missing values or duplicate records?",
    "5. Are there unusual patterns in book prices?",
    "6. Is book availability consistent across the dataset?"
]

for question in questions:
    print(question)

# Load dataset
df = pd.read_csv("cleaned_books_data.csv")

print("\n========== DATASET OVERVIEW ==========")

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# First five records
print("\nFirst Five Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Data types
print("\nData Types:")
print(df.dtypes)

# Unique values
print("\nUnique Values:")
print(df.nunique())


print("\n========== NUMERICAL ANALYSIS ==========")

print("\nAverage Book Price:")
print(df["Price"].mean())

print("\nMedian Book Price:")
print(df["Price"].median())

print("\nMinimum Book Price:")
print(df["Price"].min())

print("\nMaximum Book Price:")
print(df["Price"].max())

print("\nAverage Rating:")
print(df["Rating"].mean())

print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nPrice and Rating Correlation:")
print(df[["Price", "Rating"]].corr())

print("\n========== EDA COMPLETED ==========")


# ==========================================
# PATTERN AND ANOMALY INVESTIGATION
# ==========================================

print("\n========== PATTERN AND ANOMALY ANALYSIS ==========")

# 1. Investigate repeated book titles
print("\nRepeated Book Titles:")
repeated_titles = df[df.duplicated(subset=["Title"], keep=False)]
print(repeated_titles[["Title", "Price", "Rating"]])

# 2. Investigate unusual prices using IQR
Q1 = df["Price"].quantile(0.25)
Q3 = df["Price"].quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Price"] < lower_limit) |
    (df["Price"] > upper_limit)
]

print("\nPrice Outlier Analysis:")
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Number of Price Outliers:", len(outliers))

# 3. Check availability patterns
print("\nAvailability Distribution:")
print(df["Availability"].value_counts())

# 4. Check invalid prices and ratings
print("\nInvalid Price Records:", (df["Price"] <= 0).sum())
print("\nInvalid Rating Records:",
      (~df["Rating"].between(1, 5)).sum())

print("\nPattern and Anomaly Analysis Completed!")


# ==========================================
# HYPOTHESIS TESTING
# ==========================================



print("\n========== HYPOTHESIS TESTING ==========")

# H0: There is no linear relationship
# between book price and rating.

# H1: There is a linear relationship
# between book price and rating.

correlation, p_value = pearsonr(
    df["Price"], df["Rating"]
)

print("\nNull Hypothesis (H0):")
print("There is no linear relationship between price and rating.")

print("\nAlternative Hypothesis (H1):")
print("There is a linear relationship between price and rating.")

print("\nPearson Correlation:", correlation)
print("P-value:", p_value)

if p_value < 0.05:
    print("\nDecision: Reject the null hypothesis.")
    print("A statistically significant linear relationship exists.")
else:
    print("\nDecision: Fail to reject the null hypothesis.")
    print("No statistically significant linear relationship was found.")

print("\nHypothesis Testing Completed!")


# EDA VISUALIZATIONS

sns.set_style("whitegrid")

# 1. Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png")
plt.show()

# 2. Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.show()

# 3. Price vs Rating
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Rating", y="Price")
plt.title("Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("price_by_rating.png")
plt.show()

print("\nEDA VISUALIZATIONS GENERATED SUCCESSFULLY!")

