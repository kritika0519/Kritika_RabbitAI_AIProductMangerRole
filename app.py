import streamlit as st
import pandas as pd

st.set_page_config(page_title="Talking Rabbitt", page_icon="🐰")

st.title("Talking Rabbitt 🐰")
st.write("Upload your sales CSV and ask questions about your data.")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    
    # Read CSV safely
    try:
        df = pd.read_csv(uploaded_file, encoding="utf-8")
    except:
        df = pd.read_csv(uploaded_file, encoding="latin1")

    st.subheader("Data Preview")
    st.dataframe(df)

    st.subheader("Ask a Question")
    question = st.text_input("Example: Which region has highest revenue?")

    if question:

        question = question.lower()

        if "highest revenue" in question:

            revenue_by_region = df.groupby("Region")["Revenue"].sum()

            top_region = revenue_by_region.idxmax()
            top_value = revenue_by_region.max()

            st.success(f"{top_region} region has the highest revenue: {top_value}")

            st.bar_chart(revenue_by_region)

        elif "total revenue" in question:

            total = df["Revenue"].sum()
            st.success(f"Total revenue is {total}")

        elif "revenue by region" in question:

            revenue_by_region = df.groupby("Region")["Revenue"].sum()
            st.bar_chart(revenue_by_region)

        else:

            st.info("Try asking questions like:")
            st.write("- Which region has highest revenue?")
            st.write("- What is total revenue?")
            st.write("- Show revenue by region")