import pandas as pd

# Load the dataset
df = pd.read_csv("data/books.csv")

print("=" * 50)
print("CODEALPHA - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# 1. Dataset structure
print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. First five records
print("\n3. FIRST 5 RECORDS")
print(df.head())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate rows
print("\n6. DUPLICATE ROWS")
print(df.duplicated().sum())

# 7. Statistical summary
print("\n7. STATISTICAL SUMMARY")
print(df.describe())
# 8. Rating distribution
print("\n8. RATING DISTRIBUTION")

rating_counts = df["Rating"].value_counts().sort_index()

print(rating_counts)

print("\nMost common rating:")
print(rating_counts.idxmax())

print("\nLeast common rating:")
print(rating_counts.idxmin())
# 9. Average price by rating
print("\n9. AVERAGE PRICE BY RATING")

average_price_by_rating = (
    df.groupby("Rating")["Price"]
    .mean()
    .sort_index()
)

print(average_price_by_rating)
# 10. Price categories
print("\n10. PRICE CATEGORY DISTRIBUTION")

bins = [0, 20, 40, 60]

labels = [
    "Low Price (0-20)",
    "Medium Price (20-40)",
    "High Price (40-60)"
]

df["Price_Category"] = pd.cut(
    df["Price"],
    bins=bins,
    labels=labels
)

price_category_counts = (
    df["Price_Category"]
    .value_counts()
    .sort_index()
)

print(price_category_counts)
# 11. Outlier analysis using IQR
print("\n11. OUTLIER ANALYSIS")

Q1 = df["Price"].quantile(0.25)
Q3 = df["Price"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["Price"] < lower_bound) |
    (df["Price"] > upper_bound)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower bound:", lower_bound)
print("Upper bound:", upper_bound)

print("Number of price outliers:", len(outliers))
# 12. Relationship between Price and Rating
print("\n12. PRICE AND RATING RELATIONSHIP")

correlation = df["Price"].corr(df["Rating"])

print("Correlation between Price and Rating:", correlation)
# 13. Key questions
print("\n13. KEY EDA QUESTIONS")

print("\nQuestion 1: What is the most common book rating?")
print("Answer:", rating_counts.idxmax(), "star")

print("\nQuestion 2: What is the least common book rating?")
print("Answer:", rating_counts.idxmin(), "stars")

print("\nQuestion 3: Which rating has the highest average price?")
print(
    "Answer:",
    average_price_by_rating.idxmax(),
    "stars with an average price of",
    round(average_price_by_rating.max(), 2)
)

print("\nQuestion 4: Are higher-rated books always more expensive?")
print("Answer: No clear direct relationship is visible from the average prices.")

print("\nQuestion 5: How many price outliers are present?")
print("Answer:", len(outliers))