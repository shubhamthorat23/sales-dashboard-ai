import streamlit as st
import pandas as pd
import google.generativeai as genai
import os
from dotenv import load_dotenv

# 🔐 Load API key from .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Professional Sales Dashboard")

# 🔗 Live App Link (NEW ADD)
LIVE_URL = "https://lnkd.in/dqEjeGJb"
st.link_button("🚀 Open Live Dashboard", LIVE_URL)

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # 📄 Data Preview
    st.subheader("📄 Data Preview")
    st.dataframe(df)

    # 📊 Summary
    st.subheader("📊 Summary")
    st.write(df.describe())

    # 📊 Sales by Product
    st.subheader("📊 Sales by Product")
    if "Product" in df.columns and "Sales" in df.columns:
        product_sales = df.groupby("Product")["Sales"].sum()
        st.bar_chart(product_sales)

    # 📈 Sales Trend
    st.subheader("📈 Sales Trend")
    if "Date" in df.columns and "Sales" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors='coerce')
        df = df.dropna(subset=["Date"])
        trend = df.groupby("Date")["Sales"].sum()
        st.line_chart(trend)

    # 🌍 Sales by Region
    st.subheader("🌍 Sales by Region")
    if "Region" in df.columns and "Sales" in df.columns:
        region_sales = df.groupby("Region")["Sales"].sum()
        st.bar_chart(region_sales)

    # 🏆 Top Product
    st.subheader("🏆 Top Performing Product")
    if "Product" in df.columns and "Sales" in df.columns:
        top_product = df.groupby("Product")["Sales"].sum().idxmax()
        st.success(f"Top Product: {top_product}")

    # 🤖 AI Insights
    st.subheader("🤖 AI Insights")

    if st.button("Generate AI Insights"):
        try:
            model = genai.GenerativeModel("gemini-pro")

            sample_data = df.head(20).to_csv(index=False)

            prompt = f"""
            Analyze the following sales data and give short insights:
            {sample_data}
            """

            response = model.generate_content(prompt)

            st.success(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
