"""
Patient Recruitment Analytics Dashboard — Streamlit
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sample_data import (
    generate_recruitment_data, compute_recruitment_metrics,
    get_site_performance, forecast_enrolment
)

st.set_page_config(page_title="Patient Recruitment Analytics", layout="wide")
st.title("Clinical Trial Patient Recruitment Analytics")
st.caption("Proof-of-concept for ICON Plc — Patient Recruitment Associate I")

df = generate_recruitment_data()
metrics = compute_recruitment_metrics(df)
site_df = get_site_performance(df)
forecast = forecast_enrolment(df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Screened", metrics["total_screened"])
col2.metric("Enrolled", metrics["enrolled"])
col3.metric("Enrolment Rate", f"{metrics['enrolment_rate_pct']}%")
col4.metric("Screen Failure Rate", f"{metrics['screen_failure_rate_pct']}%")

st.divider()
tab1, tab2, tab3 = st.tabs(["Recruitment Funnel", "Site Performance", "Forecast"])

with tab1:
    st.subheader("Recruitment Status Distribution")
    fig, ax = plt.subplots()
    df["status"].value_counts().plot.bar(ax=ax, color="#0D7377")
    ax.set_ylabel("Patients")
    ax.set_xlabel("Status")
    st.pyplot(fig)
    st.subheader("Contact Channel Breakdown")
    channel_counts = df["contact_channel"].value_counts()
    st.dataframe(channel_counts.reset_index().rename(columns={"index": "Channel", "contact_channel": "Count"}))

with tab2:
    st.subheader("Site-Level Performance")
    st.dataframe(site_df, use_container_width=True)
    fig2, ax2 = plt.subplots()
    ax2.barh(site_df["site"], site_df["enrolment_rate_pct"], color="#0D7377")
    ax2.set_xlabel("Enrolment Rate %")
    st.pyplot(fig2)

with tab3:
    st.subheader("Enrolment Forecast")
    st.metric("Target Enrolment", forecast["target_enrolment"])
    st.metric("Current Enrolled", forecast["current_enrolled"])
    st.metric("Weeks to Target", f"{forecast['weeks_to_target']} weeks" if forecast["weeks_to_target"] else "N/A")
    st.metric("Weekly Rate", f"{forecast['weekly_enrolment_rate']} patients/week")
