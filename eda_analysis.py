import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("product_dataset.csv")

# Clean price column
df["Price"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .astype(float)
)

# -------------------------
# GRAPH 1: Rating Count
# -------------------------

rating_count = df["Rating"].value_counts()

plt.figure(figsize=(8,5))
rating_count.plot(kind="bar")

plt.title("Product Ratings Count")
plt.xlabel("Ratings")
plt.ylabel("Number of Products")

plt.show()

# -------------------------
# GRAPH 2: Price Distribution
# -------------------------

plt.figure(figsize=(8,5))

plt.hist(df["Price"])

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")

plt.show()

# -------------------------
# GRAPH 3: Top 10 Expensive Products
# -------------------------

top_products = df.nlargest(
    10,
    "Price"
)

plt.figure(figsize=(10,5))

plt.bar(
    top_products["Product Name"],
    top_products["Price"]
)

plt.title("Top 10 Expensive Products")
plt.xlabel("Product Name")
plt.ylabel("Price")

plt.xticks(rotation=90)

plt.show()