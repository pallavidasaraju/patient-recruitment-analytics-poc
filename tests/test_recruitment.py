"""Pytest tests for Patient Recruitment Analytics."""
import pytest
import pandas as pd
from sample_data import (
    generate_recruitment_data, compute_recruitment_metrics,
    get_site_performance, forecast_enrolment
)

def test_generate_returns_dataframe():
    df = generate_recruitment_data()
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 300

def test_required_columns():
    df = generate_recruitment_data()
    for col in ["patient_id", "site", "status", "contact_channel"]:
        assert col in df.columns

def test_metrics_keys():
    df = generate_recruitment_data()
    m = compute_recruitment_metrics(df)
    for key in ["total_screened", "enrolled", "enrolment_rate_pct"]:
        assert key in m

def test_enrolment_rate_range():
    df = generate_recruitment_data()
    m = compute_recruitment_metrics(df)
    assert 0 <= m["enrolment_rate_pct"] <= 100

def test_site_performance_dataframe():
    df = generate_recruitment_data()
    s = get_site_performance(df)
    assert isinstance(s, pd.DataFrame)
    assert "enrolment_rate_pct" in s.columns

def test_forecast_keys():
    df = generate_recruitment_data()
    f = forecast_enrolment(df)
    assert "target_enrolment" in f
    assert "current_enrolled" in f
