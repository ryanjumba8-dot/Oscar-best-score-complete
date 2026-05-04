import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Oscar Best Score Analysis", layout="wide")

# Title
st.title("🎬 Oscar Best Original Score Analysis (1934–2026)")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("oscar_best_score_complete_1934_2026.csv")
    return df

df = load_data()

# Show raw data
if st.checkbox("Show raw data"):
    st.dataframe(df)

# Basic info
st.subheader("Dataset Overview")
st.write(df.describe(include='all'))

# Handle missing values
df = df.dropna()

# Sidebar filters
st.sidebar.header("Filter Options")

if "year" in df.columns:
    year_range = st.sidebar.slider(
        "Select Year Range",
        int(df["year"].min()),
        int(df["year"].max()),
        (int(df["year"].min()), int(df["year"].max()))
    )
    df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Column selection
numeric_cols = df.select_dtypes(include='number').columns.tolist()

# Visualization section
st.subheader("📈 Data Visualizations")

# Histogram
if numeric_cols:
    col = st.selectbox("Select column for histogram", numeric_cols)
    fig, ax = plt.subplots()
    sns.histplot(df[col], kde=True, ax=ax)
    ax.set_title(f"Distribution of {col}")
    st.pyplot(fig)

# Correlation heatmap
st.subheader("Correlation Heatmap")
if len(numeric_cols) > 1:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)
else:
    st.warning("Not enough numeric columns for correlation.")

# Top categories (if categorical exists)
categorical_cols = df.select_dtypes(include='object').columns.tolist()

if categorical_cols:
    st.subheader("🏆 Top Categories")
    cat_col = st.selectbox("Select categorical column", categorical_cols)
    top_values = df[cat_col].value_counts().head(10)

    fig, ax = plt.subplots()
    top_values.plot(kind='bar', ax=ax)
    ax.set_title(f"Top 10 {cat_col}")
    st.pyplot(fig)

# Line chart over time (if year exists)
if "year" in df.columns and numeric_cols:
    st.subheader("📅 Trends Over Time")
    trend_col = st.selectbox("Select metric for trend", numeric_cols)
    
    trend_data = df.groupby("year")[trend_col].mean()
    
    fig, ax = plt.subplots()
    trend_data.plot(ax=ax)
    ax.set_title(f"{trend_col} Over Time")
    st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown("Built with Streamlit")