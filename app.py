import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Poll Results Dashboard", layout="wide")
st.title("📊 Poll Results Visualizer Dashboard")

# -----------------------------
# SAFE CSV LOADER FUNCTION
# -----------------------------
def load_data(file):
    try:
        file.seek(0)
        return pd.read_csv(file, encoding='utf-8-sig')
    except:
        file.seek(0)
        return pd.read_csv(file, encoding='latin1', errors='replace')

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        st.success("File uploaded successfully!")
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()
else:
    st.warning("No file uploaded. Using default dataset...")
    df = pd.read_csv("data/poll_data.csv")

# -----------------------------
# CHECK DATA VALIDITY
# -----------------------------
if df.empty:
    st.error("Dataset is empty. Please upload a valid CSV file.")
    st.stop()

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.write("### Columns detected:", df.columns.tolist())

# -----------------------------
# FILTERS (SAFE HANDLING)
# -----------------------------
st.sidebar.header("🔍 Filters")

if "Region" in df.columns and "Age_Group" in df.columns:

    region = st.sidebar.multiselect(
        "Select Region",
        df["Region"].dropna().unique(),
        default=df["Region"].dropna().unique()
    )

    age = st.sidebar.multiselect(
        "Select Age Group",
        df["Age_Group"].dropna().unique(),
        default=df["Age_Group"].dropna().unique()
    )

    filtered_df = df[
        (df["Region"].isin(region)) &
        (df["Age_Group"].isin(age))
    ]
else:
    st.warning("Region or Age_Group columns not found. Using full dataset.")
    filtered_df = df

# -----------------------------
# ANALYSIS
# -----------------------------
st.subheader("📊 Vote Analysis")

if "Product" in filtered_df.columns:
    vote_counts = filtered_df["Product"].value_counts()
    vote_percent = filtered_df["Product"].value_counts(normalize=True) * 100

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Vote Counts")
        st.dataframe(vote_counts)

    with col2:
        st.write("### Vote Percentage")
        st.dataframe(vote_percent)

    # -----------------------------
    # BAR CHART
    # -----------------------------
    st.subheader("📊 Product Preference")

    fig1, ax1 = plt.subplots()
    sns.countplot(x="Product", data=filtered_df, ax=ax1)
    plt.xticks(rotation=45)
    st.pyplot(fig1)

    # -----------------------------
    # PIE CHART
    # -----------------------------
    st.subheader("🥧 Vote Share")

    fig2, ax2 = plt.subplots()
    vote_counts.plot.pie(autopct='%1.1f%%', ax=ax2)
    ax2.set_ylabel("")
    st.pyplot(fig2)

else:
    st.warning("Column 'Product' not found in dataset.")

# -----------------------------
# REGION ANALYSIS
# -----------------------------
if "Region" in filtered_df.columns and "Product" in filtered_df.columns:
    st.subheader("🌍 Region-wise Analysis")

    fig3, ax3 = plt.subplots()
    sns.countplot(x="Region", hue="Product", data=filtered_df, ax=ax3)
    plt.xticks(rotation=45)
    st.pyplot(fig3)

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("💡 Insights")

if "Product" in filtered_df.columns and not filtered_df.empty:
    top_product = filtered_df["Product"].value_counts().idxmax()
    st.success(f"🏆 Most Preferred Product: {top_product}")
else:
    st.warning("Insufficient data for insights.")