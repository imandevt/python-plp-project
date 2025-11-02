# ===============================
# CORD-19 Data Explorer App
# ===============================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------
# App Title and Description
# --------------------------------
st.title("🧬 CORD-19 Data Explorer")
st.write("""
This simple Streamlit app explores COVID-19 research publications from the CORD-19 dataset.  
You can filter publications by year and view trends in research output.
""")

# --------------------------------
# Load Dataset
# --------------------------------
try:
    df = pd.read_csv("metadata.csv", low_memory=False)
    st.success("✅ Dataset loaded successfully!")
except FileNotFoundError:
    st.error("⚠️ File not found! Please make sure 'metadata.csv' is in the same folder as this app.")
    st.stop()

# --------------------------------
# Data Preparation
# --------------------------------
# Convert 'publish_time' to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract publication year
df['year'] = df['publish_time'].dt.year

# Drop rows without year information
df = df.dropna(subset=['year'])

# --------------------------------
# Interactive Year Range Selection
# --------------------------------
min_year = int(df['year'].min())
max_year = int(df['year'].max())

year_range = st.slider(
    "📅 Select Year Range:",
    min_value=min_year,
    max_value=max_year,
    value=(2020, 2021)
)

# Filter dataset based on year range
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# --------------------------------
# Visualization: Publications by Year
# --------------------------------
st.subheader("📊 Publications by Year")

year_counts = filtered_df['year'].value_counts().sort_index()

# Create the bar chart
fig, ax = plt.subplots(figsize=(10, 5))
sns.barplot(
    x=year_counts.index,
    y=year_counts.values,
    ax=ax,
    palette="coolwarm"
)

ax.set_title("Publications by Year", fontsize=14, weight="bold")
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Number of Publications", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

# --------------------------------
# Sample Data Display
# --------------------------------
st.subheader("📄 Sample of Filtered Data")
st.dataframe(filtered_df[['title', 'publish_time', 'journal', 'authors']].head(10))

# --------------------------------
# Optional Statistics Summary
# --------------------------------
st.subheader("📈 Summary Statistics")
st.write(filtered_df.describe(include='all'))
