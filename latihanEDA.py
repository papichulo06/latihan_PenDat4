import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Netflix TV Shows and Movies.csv")

plt.figure(figsize=(6, 6))
df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['#ff9999','#66b3ff'])
plt.title("Proportion of Movies vs TV Shows")
plt.ylabel('')
plt.show()

plt.figure(figsize=(8, 6))
sns.histplot(df['imdb_score'], bins=20, kde=True, color='green')
plt.title("Distribution of IMDb Scores")
plt.show()

plt.figure(figsize=(10, 6))
top_countries = df['age_certification'].value_counts().head(5)
sns.barplot(x=top_countries.index, y=top_countries.values, palette='viridis')
plt.title("Top 5 Age Certifications")
plt.show()