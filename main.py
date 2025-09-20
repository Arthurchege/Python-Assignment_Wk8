# cord19_analysis_simple.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from collections import Counter

# ==========================
# Streamlit App Title
# ==========================
st.title("CORD-19 Data Explorer")
st.write("A simple analysis of COVID-19 research papers")

# ==========================
# Load Dataset
# ==========================
try:
    df = pd.read_csv("metadata.csv")
    st.success("✅ Dataset loaded successfully!")
    st.write("First 5 rows:")
    st.dataframe(df.head())

except FileNotFoundError:
    st.error("❌ metadata.csv not found in the project folder.")
    st.stop()

# ==========================
# Clean Data
# ==========================
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['title', 'publish_time'])
df['year'] = df['publish_time'].dt.year
df['title_word_count'] = df['title'].apply(lambda x: len(str(x).split()))

# ==========================
# Basic Analysis
# ==========================
st.write("Publications per year:")
year_counts = df['year'].value_counts().sort_index()
st.bar_chart(year_counts)

st.write("Top 10 Journals:")
top_journals = df['journal'].value_counts().head(10)
st.bar_chart(top_journals)

st.write("Top 10 words in titles:")
word_freq = Counter(" ".join(df['title']).split()).most_common(10)
st.write(word_freq)

# ==========================
# Visualizations
# ==========================
sns.set(style="whitegrid")

# Line Chart: Publications over time
plt.figure(figsize=(8, 4))
plt.plot(year_counts.index, year_counts.values, marker='o')
plt.title("Publications Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
st.pyplot(plt)

# Bar Chart: Top Journals
plt.figure(figsize=(8, 4))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top 10 Journals")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
st.pyplot(plt)

# Histogram: Title Word Count
plt.figure(figsize=(8, 4))
plt.hist(df['title_word_count'], bins=20, color="lightblue", edgecolor="black")
plt.title("Title Word Count Distribution")
plt.xlabel("Number of Words")
plt.ylabel("Frequency")
st.pyplot(plt)

# Scatter Plot: Year vs Title Word Count
plt.figure(figsize=(8, 4))
sns.scatterplot(x="year", y="title_word_count", data=df, alpha=0.5)
plt.title("Title Word Count vs Publication Year")
plt.xlabel("Year")
plt.ylabel("Title Word Count")
st.pyplot(plt)

# ==========================
# Observations
# ==========================
st.write("### Observations")
st.write("""
1. Most publications appear after 2019 due to COVID-19.
2. Some journals dominate research output.
3. Most paper titles are short; a few are long.
4. Title length slightly increases over the years.
""")
