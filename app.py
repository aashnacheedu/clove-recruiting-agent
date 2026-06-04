import csv
import html
from pathlib import Path

import streamlit as st

from scoring import generate_outreach, rank_candidates


DATA_PATH = Path("sample_candidates.csv")


def load_candidates():
    with DATA_PATH.open("r", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
        return [
            {key.strip(): value.strip() for key, value in row.items()}
            for row in rows
        ]


def render_metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_title(title):
    st.markdown(
        f"""
        <h2 class="section-title">{title}</h2>
        """,
        unsafe_allow_html=True,
    )


def section_subtitle(title):
    st.markdown(
        f"""
        <h3 class="section-subtitle">{title}</h3>
        """,
        unsafe_allow_html=True,
    )


st.set_page_config(
    page_title="Clove Recruiting Agent",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                linear-gradient(rgba(255, 255, 255, 0.035) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px),
                linear-gradient(135deg, #06162e 0%, #0a2442 45%, #173b63 100%);
            background-size: 48px 48px, 48px 48px, 100% 100%;
            color: #f8fafc;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1180px;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #ffffff;
            letter-spacing: -0.02em;
        }

        p, div, span {
            color: #dbeafe;
        }

        label {
            color: #8fb3d9 !important;
            font-size: 11px !important;
            font-weight: 700 !important;
            letter-spacing: 0.12em !important;
            text-transform: uppercase !important;
        }

        .hero-card {
            background: rgba(4, 18, 38, 0.76);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 22px;
            padding: 28px 32px;
            margin: 0 auto 24px auto;
            max-width: 760px;
            box-shadow: 0 20px 55px rgba(0, 0, 0, 0.34);
            text-align: center;
        }

        .brand-title {
            font-size: 34px;
            font-weight: 800;
            color: #ffffff;
            margin-bottom: 8px;
            text-align: center;
        }

        .brand-subtitle {
            font-size: 12px;
            color: #8fb3d9;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            margin-bottom: 20px;
            font-weight: 700;
            text-align: center;
        }

        .hero-title {
            font-size: 27px;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 0;
            text-align: center;
        }

        .section-title {
            color: #ffffff;
            font-size: 26px;
            font-weight: 750;
            margin-top: 30px;
            margin-bottom: 14px;
        }

        .section-subtitle {
            color: #ffffff;
            font-size: 20px;
            font-weight: 700;
            margin-top: 12px;
            margin-bottom: 12px;
        }

        .metric-card {
            background: rgba(7, 28, 58, 0.78);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 16px;
            padding: 18px;
            min-height: 96px;
            box-shadow: 0 12px 26px rgba(0, 0, 0, 0.22);
        }

        .metric-label {
            color: #8fb3d9;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 10px;
        }

        .metric-value {
            color: #ffffff;
            font-size: 23px;
            font-weight: 800;
        }

        .recommendation-box {
            background: rgba(7, 28, 58, 0.86);
            border: 1px solid rgba(143, 179, 217, 0.34);
            border-radius: 14px;
            padding: 15px;
            color: #ffffff;
            margin-top: 12px;
        }

        .draft-box {
            background: rgba(6, 22, 46, 0.92);
            color: #ffffff;
            border: 1px solid rgba(143, 179, 217, 0.42);
            border-radius: 14px;
            padding: 18px;
            white-space: pre-wrap;
            line-height: 1.55;
            font-size: 15px;
            margin-bottom: 16px;
        }

        .stTextInput input {
            background-color: rgba(6, 22, 46, 0.88);
            color: #ffffff;
            border: 1px solid rgba(143, 179, 217, 0.42);
            border-radius: 10px;
            padding: 12px;
        }

        .stTextInput input:focus {
            border-color: rgba(255, 255, 255, 0.76);
            box-shadow: none;
        }

        .stSelectbox div[data-baseweb="select"] > div {
            background-color: rgba(6, 22, 46, 0.88);
            color: #ffffff;
            border: 1px solid rgba(143, 179, 217, 0.42);
            border-radius: 10px;
        }

        div[data-testid="stDataFrame"] {
            background: rgba(4, 18, 38, 0.72);
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.10);
        }

        .stTable {
            background: rgba(4, 18, 38, 0.72);
            border-radius: 14px;
        }

        div.stButton > button {
            background: #06162e;
            color: #ffffff;
            border: 1px solid rgba(143, 179, 217, 0.42);
            border-radius: 10px;
            font-size: 14px;
            font-weight: 700;
            padding: 0.65rem 1.1rem;
        }

        div.stButton > button:hover {
            background: #0a2442;
            color: #ffffff;
            border: 1px solid rgba(255, 255, 255, 0.60);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-card">
        <div class="brand-title">Clove Dental</div>
        <div class="brand-subtitle">Clove OS Intelligence Platform</div>
        <div class="hero-title">Recruiting Agent</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write(
    "This working sample uses mock candidate data to demonstrate how a recruiting agent "
    "could score receptionist and front-office candidates based on commute, dental "
    "experience, tenure, and technical front-office skills."
)

input_col_1, input_col_2 = st.columns(2)

with input_col_1:
    office_location = st.text_input("Office location", "Los Angeles, CA")

with input_col_2:
    role = st.text_input("Role", "Receptionist")

candidates = rank_candidates(load_candidates())

top_candidate = candidates[0]
qualified_candidates = [
    candidate for candidate in candidates if int(candidate["commute_minutes"]) <= 30
]

metric_col_1, metric_col_2, metric_col_3, metric_col_4 = st.columns(4)

with metric_col_1:
    render_metric_card("Candidates reviewed", len(candidates))

with metric_col_2:
    render_metric_card("Qualified by commute", len(qualified_candidates))

with metric_col_3:
    render_metric_card("Top candidate score", f"{top_candidate['total_score']} / 100")

with metric_col_4:
    render_metric_card("Top recommendation", top_candidate["recommendation"].split(":")[0])

section_title("Ranked Candidates")

summary_rows = [
    {
        "Candidate": candidate["candidate_name"],
        "Location": candidate["current_location"],
        "Commute": f"{candidate['commute_minutes']} min",
        "Dental Exp.": f"{candidate['dental_experience_years']} yrs",
        "Tenure": f"{candidate['tenure_months']} mo",
        "Score": candidate["total_score"],
        "Recommendation": candidate["recommendation"],
    }
    for candidate in candidates
]

st.dataframe(summary_rows, width="stretch", hide_index=True)

selected_name = st.selectbox(
    "Select a candidate to review",
    [candidate["candidate_name"] for candidate in candidates],
)

selected_candidate = next(
    candidate for candidate in candidates if candidate["candidate_name"] == selected_name
)

section_title("Candidate Review")

left_col, right_col = st.columns(2)

with left_col:
    section_subtitle("Candidate Profile")
    st.write(f"Name: {selected_candidate['candidate_name']}")
    st.write(f"Current location: {selected_candidate['current_location']}")
    st.write(f"Commute: {selected_candidate['commute_minutes']} minutes")
    st.write(f"Role applied: {selected_candidate['role_applied']}")
    st.write(f"Availability: {selected_candidate['availability']}")
    st.write(f"Technical/front-office skills: {selected_candidate['technical_skills']}")
    st.write(f"Notes: {selected_candidate['notes']}")

with right_col:
    section_subtitle("Score Breakdown")
    st.write(f"Location: {selected_candidate['location_score']} / 25")
    st.write(f"Dental experience: {selected_candidate['dental_score']} / 30")
    st.write(f"Tenure: {selected_candidate['tenure_score']} / 20")
    st.write(f"Technical skills: {selected_candidate['technical_score']} / 15")
    st.write(f"Communication/service fit: {selected_candidate['service_score']} / 10")
    st.write(f"Total score: {selected_candidate['total_score']} / 100")
    st.markdown(
        f"""
        <div class="recommendation-box">
            Recommendation: {selected_candidate['recommendation']}
        </div>
        """,
        unsafe_allow_html=True,
    )

section_title("Generated Outreach Draft")

if int(selected_candidate["commute_minutes"]) > 30:
    st.warning("Candidate is not recommended because commute exceeds 30 minutes.")
else:
    outreach_draft = generate_outreach(selected_candidate, office_location, role)
    safe_draft = html.escape(outreach_draft)

    st.markdown(
        f"""
        <div class="draft-box">{safe_draft}</div>
        """,
        unsafe_allow_html=True,
    )

    button_col_1, button_col_2 = st.columns([1, 1])

    with button_col_1:
        if st.button("Copy Draft"):
            st.success(
                "Copied. Demo note: in production, this would copy the outreach draft to the recruiter clipboard."
            )

    with button_col_2:
        if st.button("Send Outreach"):
            st.warning(
                "Demo action only. Sending will be functional once connected to an email, SMS, ATS, or recruiting system."
            )

section_title("Scoring Logic")

st.write(
    "Candidates over 30 minutes from the office are not recommended, regardless of score. "
    "Candidates within the commute requirement are scored out of 100 points."
)

scoring_rows = [
    {
        "Category": "Location",
        "Weight": "25",
        "Criteria": "Commute time to office",
    },
    {
        "Category": "Dental experience",
        "Weight": "30",
        "Criteria": "Years in dental office or similar environment",
    },
    {
        "Category": "Tenure",
        "Weight": "20",
        "Criteria": "Stability across prior roles",
    },
    {
        "Category": "Technical skills",
        "Weight": "15",
        "Criteria": "Open Dental, Dentrix, scheduling, insurance, phones, billing, Sheets, CRM",
    },
    {
        "Category": "Communication/service fit",
        "Weight": "10",
        "Criteria": "Patient-facing and front-desk experience",
    },
]

st.dataframe(scoring_rows, width="stretch", hide_index=True)

section_title("Integration Notes")

st.write(
    "This working sample uses mock data. In production, the same candidate schema could "
    "be populated from Indeed, Manatal, Google Sheets, or another recruiting source of truth. "
    "The scoring layer would remain separate from the integration layer so Clove could change "
    "ATS tools without rewriting the candidate evaluation logic."
)