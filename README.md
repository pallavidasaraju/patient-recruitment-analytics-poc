# Clinical Trial Patient Recruitment Analytics POC

A Python/Streamlit proof-of-concept demonstrating patient recruitment analytics for clinical trials — simulating site outreach tracking, enrolment funnel analysis, recruitment performance dashboards, and enrolment forecasting.

## What It Does

- **Recruitment funnel analysis** — tracks patients from screening through eligibility, enrolment, screen failure, and withdrawal
- **Site performance dashboards** — per-site enrolment rates and recruitment performance comparisons
- **Contact channel analytics** — breakdown of recruitment by helpline, email, digital platform, referral, and outreach
- **Enrolment forecasting** — projects weeks-to-target based on current weekly enrolment rate

## Architecture

```
patient-recruitment-analytics-poc/
├── app.py              # Streamlit dashboard
├── sample_data.py      # Synthetic recruitment data + analytics logic
├── tests/
│   └── test_recruitment.py
├── requirements.txt
└── README.md
```

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Running Tests

```bash
pytest tests/ -v
```

## Relevance to the Role

Built by Pallavi Dasaraju as a proof of concept for the Patient Recruitment Associate I role at ICON Plc.
