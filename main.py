
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("music_streaming.csv")

print(df.head())
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.columns)

df["streams"] = pd.to_numeric(df["streams"], errors="coerce")

print("\nMissing Values:")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

print("\nDescriptive Statistics:")
print(df.describe())

print("\nMean:")
print(df.select_dtypes("number").mean())

print("\nMedian:")
print(df.select_dtypes("number").median())

top_artists = df["artist(s)_name"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_artists.plot(kind="bar")
plt.title("Top 10 Artists")
plt.xlabel("Artist")
plt.ylabel("Number of Songs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["streams"].dropna(), bins=20, edgecolor="black")
plt.title("Distribution of Music Streams")
plt.xlabel("Streams")
plt.ylabel("Number of Songs")
plt.show()

plt.figure(figsize=(7, 5))
plt.boxplot(df["danceability_%"])
plt.title("Danceability Distribution")
plt.ylabel("Danceability (%)")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["danceability_%"], df["energy_%"], alpha=0.6)
plt.title("Energy vs Danceability")
plt.xlabel("Danceability (%)")
plt.ylabel("Energy (%)")
plt.show()

year_count = df["released_year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
plt.plot(year_count.index, year_count.values, marker="o")
plt.title("Songs Released by Year")
plt.xlabel("Year")
plt.ylabel("Number of Songs")
plt.grid()
plt.show()

mode_count = df["mode"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(mode_count, labels=mode_count.index, autopct="%1.1f%%")
plt.title("Music Mode Distribution")
plt.show()

numeric_df = df.select_dtypes("number")

plt.figure(figsize=(12, 8))
sns.heatmap(numeric_df.corr(), annot=False, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

print("\nTop 10 Songs by Streams:")
print(df.nlargest(10, "streams")[
    ["track_name", "artist(s)_name", "streams"]
])

print("\nMusic Streaming Data Exploration Completed Successfully!")
