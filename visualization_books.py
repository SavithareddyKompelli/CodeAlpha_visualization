import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1️⃣ Load dataset
try:
    df = pd.read_csv("scraped_books_cleaned.csv")
except:
    df = pd.read_csv("scraped_books.csv")
    df["Price"] = df["Price"].str.replace("Â", "", regex=False)
    df["Price"] = df["Price"].str.replace("£", "", regex=False)
    df["Price"] = df["Price"].astype(float)

print("Dataset loaded successfully")

# Close any previous graph windows
plt.close('all')

# 2️⃣ Visualization 1 — Average Price by Rating
plt.figure(figsize=(8, 5))
avg_price = df.groupby("Rating")["Price"].mean().sort_values()
sns.barplot(x=avg_price.index, y=avg_price.values)
plt.title("Average Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.savefig("avg_price_by_rating.png")
plt.close()

# 3️⃣ Visualization 2 — Top 15 Most Expensive Books
plt.figure(figsize=(10, 6))
top15 = df.sort_values("Price", ascending=False).head(15)
sns.barplot(y=top15["Title"], x=top15["Price"])
plt.title("Top 15 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")
plt.savefig("top_expensive_books.png")
plt.close()

# 4️⃣ Visualization 3 — Price Trend (Sorted)
plt.figure(figsize=(10, 5))
sorted_prices = df["Price"].sort_values().reset_index(drop=True)
plt.plot(sorted_prices)
plt.title("Price Trend (Low to High)")
plt.xlabel("Book Index")
plt.ylabel("Price (£)")
plt.savefig("price_trend.png")
plt.close()

print("\n🎉 Task 3 Visualizations Generated Successfully!")
