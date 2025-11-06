import streamlit as st
import pandas as pd
from modules.ratio_analysis import perform_ratio_analysis
from modules.benford_test import run_benford_test
from modules.trend_analysis import run_trend_analysis
from modules.report_generator import generate_report

st.set_page_config(page_title="FAIT - Forensic Accounting Investigation Tool", layout="wide")

st.title("🔍 FAIT: Forensic Accounting Investigation Tool")
st.markdown("Upload a financial dataset (Excel or CSV). The app will run automated forensic tests: Ratio Analysis, Benford's Law, and Trend/Anomaly detection.")

uploaded_file = st.file_uploader("Upload Excel or CSV file", type=["csv", "xlsx"])

def safe_load(uploaded):
    try:
        if uploaded.name.endswith(".xlsx") or uploaded.name.endswith(".xls"):
            return pd.read_excel(uploaded)
        else:
            return pd.read_csv(uploaded)
    except Exception as e:
        st.error(f"Failed to read file: {e}")
        return None

if uploaded_file:
    df = safe_load(uploaded_file)
    if df is None:
        st.stop()

    st.success(f"✅ File loaded successfully: {df.shape[0]} rows and {df.shape[1]} columns")


    # 1) Ratio Analysis
    st.header("1️⃣ Ratio Analysis")
    ratio_df, ratio_score = perform_ratio_analysis(df)
    st.dataframe(ratio_df, use_container_width=True)
    st.metric("Ratio Health Score", f"{ratio_score:.2f}")


    # 2) Benford's Law
    st.header("2️⃣ Benford's Law Test")
    benford_fig, benford_score = run_benford_test(df)
    st.pyplot(benford_fig)
    st.metric("Benford Score", f"{benford_score:.2f}")


    # 3) Trend Analysis
    st.header("3️⃣ Trend & Anomaly Detection")
    trend_fig, trend_score = run_trend_analysis(df)
    st.pyplot(trend_fig)
    st.metric("Trend Stability Score", f"{trend_score:.2f}")


    # Final score
    final_score = round((0.4 * ratio_score + 0.3 * benford_score + 0.3 * trend_score), 2)
    st.header("📊 Final Fraud Likelihood")
    st.metric("Fraud Risk (%)", f"{final_score:.2f}")

    # Download/Report
    if st.button("Generate PDF Report (server-side)"):
        try:
            out_path = generate_report(df, ratio_df, final_score)
            with open(out_path, "rb") as f:
                st.download_button("Download Report", data=f, file_name="FAIT_Report.pdf", mime='application/pdf')
        except Exception as e:
            st.error(f"Failed to generate report: {e}")
