import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(page_title="Retail AI Dashboard", layout="wide")
st.title("Retail AI Inventory Dashboard — Pooja")

# -------- Helper: find CSV or CSV.CSV --------
def find_file(name):
    candidates = [
        f"{name}.csv",
        f"{name}.CSV",
        f"{name}.csv.csv",
        f"{name}.xlsx",
        f"{name}.xls",
    ]
    for f in candidates:
        if os.path.isfile(f):
            return f
    return None

# -------- Safe Loader --------
@st.cache_data
def load(name):
    path = find_file(name)
    if path is None:
        return None
    try:
        if path.endswith(".xlsx"):
            df = pd.read_excel(path)
        else:
            df = pd.read_csv(path)
        df.columns = [c.lower().strip() for c in df.columns]
        return df
    except:
        return None

# -------- Load all datasets --------
sales = load("sales")
stock = load("stock")
ai_alerts = load("ai_alerts")
store_alerts = load("store_alerts")
expiry = load("expiry_alerts")
historical = load("historical_analysis")
rankings = load("product_rankings")
future_daily = load("future_prediction_daily")
future_summary = load("future_prediction_summary")
social = load("social_trends")
trend_reco = load("trend_based_recommendations")
buying = load("buying_recommendations")
transfer = load("transfer_suggestions")

# -------- Table + Download button --------
def show(df, name):
    if df is None:
        st.warning(f"{name} not found ❌")
        return
    st.dataframe(df)
    st.download_button(
        f"Download {name}",
        df.to_csv(index=False).encode("utf-8"),
        file_name=f"{name}.csv",
        mime="text/csv"
    )

# -------- Sidebar Menu --------
page = st.sidebar.selectbox(
    "Choose page",
    [
        "Overview",
        "AI Alerts",
        "Store Alerts",
        "Expiry Tracker",
        "Forecast & Trends",
        "Social Trends & Buying Suggestions",
        "Transfer Suggestions",
        "Files"
    ]
)

# =======================================================
# 1️⃣ *Overview Page*
# =======================================================
if page == "Overview":
    st.header("Overview & KPIs")

    col1, col2, col3, col4 = st.columns(4)

    total_products = rankings["product_id"].nunique() if rankings is not None else 0
    total_stores = store_alerts["store_id"].nunique() if store_alerts is not None else 0
    low_count = ai_alerts[ai_alerts["status"] == "low_stock"].shape[0] if ai_alerts is not None else 0
    overstock_count = ai_alerts[ai_alerts["status"] == "overstock"].shape[0] if ai_alerts is not None else 0

    col1.metric("Total Products", total_products)
    col2.metric("Stores", total_stores)
    col3.metric("Low Stock", low_count)
    col4.metric("Overstock", overstock_count)

    st.subheader("Top 20 Best Selling Products")
    show(rankings, "product_rankings")

    st.subheader("Buying Recommendations")
    show(buying, "buying_recommendations")

# =======================================================
# 2️⃣ *AI Alerts Page*
# =======================================================
elif page == "AI Alerts":
    st.header("AI Alerts")
    show(ai_alerts, "ai_alerts")

# =======================================================
# 3️⃣ *Store Alerts Page*
# =======================================================
elif page == "Store Alerts":
    st.header("Store Alerts")
    show(store_alerts, "store_alerts")

# =======================================================
# 4️⃣ *Expiry Tracker Page*
# =======================================================
elif page == "Expiry Tracker":
    st.header("Expiry Alerts")
    show(expiry, "expiry_alerts")

# =======================================================
# 5️⃣ *Forecast & Trends Page*
# =======================================================
elif page == "Forecast & Trends":
    st.header("Forecast Summary")
    show(future_summary, "future_prediction_summary")

    st.header("Daily Predictions")
    show(future_daily, "future_prediction_daily")

    st.header("Historical Analysis")
    show(historical, "historical_analysis")

# =======================================================
# 6️⃣ *Social Trends + Buying Suggestions Page*
# =======================================================
elif page == "Social Trends & Buying Suggestions":
    st.header("Social Trends")
    show(social, "social_trends")

    st.header("Trend Recommendations")
    show(trend_reco, "trend_based_recommendations")

    st.header("Buying Recommendations")
    show(buying, "buying_recommendations")

# =======================================================
# 7️⃣ *Transfer Suggestions Page*
# =======================================================
elif page == "Transfer Suggestions":
    st.header("Store-to-Store Transfers")
    show(transfer, "transfer_suggestions")

# =======================================================
# 8️⃣ *Files Page*
# =======================================================
elif page == "Files":
    st.header("File Status")
    for name in [
        "sales","stock","ai_alerts","store_alerts","expiry_alerts",
        "historical_analysis","product_rankings","future_prediction_daily",
        "future_prediction_summary","social_trends","trend_based_recommendations",
        "buying_recommendations","transfer_suggestions"
    ]:
        f = find_file(name)
        st.write(f"📄 {name} → {'FOUND ✅' if f else 'NOT FOUND ❌'}")