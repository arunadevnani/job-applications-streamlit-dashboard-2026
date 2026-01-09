import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Job Applications Dashboard")

# Load data
df = pd.read_csv("jobapplication.csv")

# Show raw data
st.subheader("📄 Job Applications Data")
st.dataframe(df)

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("🔍Job Filters")

city = st.sidebar.multiselect(
    "Select Location",
    options=df["Location"].unique(),
    default=df["Location"].unique()
)

status = st.sidebar.multiselect(
    "Select Status",
    options=df["Status"].unique(),
    default=df["Status"].unique()
)

filtered_df = df[
    (df["Location"].isin(city)) &
    (df["Status"].isin(status))
]

# ----------------------------
# Charts Section
# ----------------------------
st.subheader("📊 Visual Insights")

col1, col2 = st.columns(2)

# 1️⃣ Applications by Status (Small Bar Chart)
with col1:
    st.markdown("### Applications by Status")
    
    status_count = filtered_df["Status"].value_counts()

    fig, ax = plt.subplots(figsize=(4,3))

    colors = ["tab:blue", "tab:orange"]

    status_count.plot(kind="bar", color=colors, ax=ax)

    ax.set_xlabel("Status")
    ax.set_ylabel("Count")
    st.pyplot(fig)

# 2️⃣ Applications by City
with col2:
    st.markdown("### Applications by City")
    city_count = filtered_df["Location"].value_counts()

    fig, ax = plt.subplots(figsize=(4,3))

    colors=["tab:pink", "tab:gray", "tab:olive", "tab:cyan"]

    city_count.plot(kind="bar", color=colors, ax=ax)

    ax.set_xlabel("City")
    ax.set_ylabel("Count")
    st.pyplot(fig)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🏠 Work Mode Distribution")

    colors = ['#ff9999', '#66b3ff' ]
    explode = [0.1, 0]  # highlight first slice
    wfh_count = filtered_df["WFH/WFO"].value_counts()

    fig, ax = plt.subplots(figsize=(4,2))
    wfh_count.plot(kind="pie", colors=colors, autopct="%1.1f%%", startangle=120, shadow=True, explode=explode, ax=ax)
    ax.set_ylabel("")
    st.pyplot(fig)


with col2:
    st.markdown("### 🏢 Top Companies")

    company_count = df["Companies Name"].value_counts().head(10)

# Create figure
    fig, ax = plt.subplots(figsize=(7, 4))
    colors = [
    "tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple",
    "tab:brown", "tab:pink", "tab:gray", "tab:olive", "tab:cyan"
    ]

    ax.barh(company_count.index, company_count.values, color=colors)

    ax.set_xlabel("Number of Applications")
    ax.set_ylabel("Company Name")
    ax.set_title("Top 10 Companies Applied")

    st.pyplot(fig)

st.subheader("📈 Role-wise Applications by Location")

# Group data by Location and Role
grouped = (
    filtered_df
    .groupby(["Location", "Role"])
    .size()
    .reset_index(name="Count")
)

fig, ax = plt.subplots(figsize=(8, 4))

# Plot one line per location
for location in grouped["Location"].unique():
    location_data = grouped[grouped["Location"] == location]

    ax.plot(
        location_data["Role"],
        location_data["Count"],
        marker="o",
        label=location
    )

ax.set_xlabel("Job Role")
ax.set_ylabel("Number of Applications")
ax.legend(title="Location")
ax.grid(True)
#plt.xticks(rotation=30)

st.pyplot(fig)