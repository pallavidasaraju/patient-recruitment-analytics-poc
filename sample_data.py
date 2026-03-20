"""
Patient Recruitment Analytics — Sample Data Generator
Generates synthetic clinical trial patient recruitment data.
"""
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

SITES = ["Site A - Warwick", "Site B - Coventry", "Site C - Birmingham",
         "Site D - Leicester", "Site E - Nottingham"]
STATUSES = ["Screened", "Eligible", "Enrolled", "Screen Failure", "Withdrawn"]
STATUS_WEIGHTS = [0.35, 0.20, 0.25, 0.15, 0.05]
CONTACT_CHANNELS = ["Helpline", "Email", "Digital Platform", "Referral", "Site Outreach"]


def generate_recruitment_data(n_patients: int = 300, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic patient recruitment data."""
    random.seed(seed)
    np.random.seed(seed)
    base_date = datetime(2025, 6, 1)
    records = []
    for i in range(n_patients):
        site = random.choice(SITES)
        status = random.choices(STATUSES, weights=STATUS_WEIGHTS)[0]
        contact_channel = random.choice(CONTACT_CHANNELS)
        screen_date = base_date + timedelta(days=random.randint(0, 180))
        records.append({
            "patient_id": f"PT-{i+1:04d}",
            "site": site,
            "status": status,
            "contact_channel": contact_channel,
            "screen_date": screen_date.strftime("%Y-%m-%d"),
            "age": random.randint(18, 75),
            "days_to_enrolment": random.randint(3, 30) if status == "Enrolled" else None
        })
    return pd.DataFrame(records)


def compute_recruitment_metrics(df: pd.DataFrame) -> dict:
    """Compute key recruitment KPIs."""
    total = len(df)
    enrolled = (df["status"] == "Enrolled").sum()
    screen_failures = (df["status"] == "Screen Failure").sum()
    withdrawn = (df["status"] == "Withdrawn").sum()
    enrolment_rate = round((enrolled / total) * 100, 1)
    screen_failure_rate = round((screen_failures / total) * 100, 1)
    return {
        "total_screened": total,
        "enrolled": int(enrolled),
        "screen_failures": int(screen_failures),
        "withdrawn": int(withdrawn),
        "enrolment_rate_pct": enrolment_rate,
        "screen_failure_rate_pct": screen_failure_rate
    }


def get_site_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-site recruitment performance."""
    result = []
    for site in df["site"].unique():
        site_df = df[df["site"] == site]
        enrolled = (site_df["status"] == "Enrolled").sum()
        result.append({
            "site": site,
            "total_screened": len(site_df),
            "enrolled": int(enrolled),
            "enrolment_rate_pct": round((enrolled / len(site_df)) * 100, 1) if len(site_df) > 0 else 0.0
        })
    return pd.DataFrame(result).sort_values("enrolment_rate_pct", ascending=False)


def forecast_enrolment(df: pd.DataFrame, target: int = 250) -> dict:
    """Simple linear enrolment forecast."""
    enrolled = (df["status"] == "Enrolled").sum()
    remaining = max(0, target - enrolled)
    weekly_rate = enrolled / 26  # assuming 26 weeks
    weeks_to_target = round(remaining / weekly_rate, 1) if weekly_rate > 0 else None
    return {
        "target_enrolment": target,
        "current_enrolled": int(enrolled),
        "remaining": int(remaining),
        "weekly_enrolment_rate": round(weekly_rate, 1),
        "weeks_to_target": weeks_to_target
    }
