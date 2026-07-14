import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix.csv")

#Rating  Distribution Graph
plt.figure(figsize=(10,6))

sns.countplot(
    y=df["rating"],
    order=df["rating"].value_counts().index,
    palette="viridis"
)

plt.title("Netflix Content Ratings Distribution")
plt.xlabel("Number of Titles")
plt.ylabel("Ratings")

plt.show()

# Release Year Graph
plt.figure(figsize=(10,5))

df["release_year"].value_counts().head(10).plot(
    kind="bar",
    color="orange"
)

plt.title("Top 10 Release Years")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.show()

#Missing Values Graph
missing = df.isnull().sum()

plt.figure(figsize=(8,5))

missing.plot(
    kind="bar",
    color="red"
)

plt.title("Missing Values Analysis")
plt.ylabel("Count")

plt.show()


