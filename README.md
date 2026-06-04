# Clove Recruiting Agent

This is a small working sample of a recruiting agent for Clove Dental. It uses mock candidate data to demonstrate how candidates for a receptionist or front-office role could be scored, ranked, reviewed, and prepared for outreach.

The goal of this prototype is to show how a practical AI workflow could support recruiting operations while keeping a recruiter or hiring lead in control of final decisions.

## What this app demonstrates

- Candidate scoring based on commute, dental experience, tenure, and technical/front-office skills
- A hard commute rule requiring candidates to be within 30 minutes of the office
- Score breakdowns for recruiter review
- Recommendation bands for prioritizing outreach
- A generated outreach draft for qualified candidates
- Demo copy and send actions with notes about production integrations
- A simple structure that could later connect to Indeed, Manatal, Google Sheets, or another recruiting system

## Scoring model

Candidates are scored out of 100 points.

Location: 25 points  
Dental experience: 30 points  
Tenure: 20 points  
Technical/front-office skills: 15 points  
Communication/service fit: 10 points  

Candidates more than 30 minutes from the office are not recommended, regardless of total score.

## Recommendation bands

85 to 100: Strong fit, prioritize outreach  
70 to 84: Good fit, recruiter review  
55 to 69: Possible fit, review if pipeline is thin  
Below 55: Do not prioritize  
Over 30 minute commute: Not recommended regardless of score  

## Technical and front-office skills assessed

The prototype looks for skills such as:

- Open Dental
- Dentrix
- Insurance verification
- Scheduling
- Phones
- Patient intake
- Billing
- Google Sheets
- CRM
- Email tools

## Integration approach

This prototype uses mock data only. It does not use real candidate information, Clove Dental data, API credentials, or protected information.

In production, the same candidate schema could be populated by Indeed, Manatal, Google Sheets, or another recruiting source. The scoring logic is intentionally separated from the app interface so the evaluation model can be reused across different integrations.

A production version could follow this flow:

Candidate source  
Indeed, Manatal, Google Sheets, or ATS export  
Normalized candidate schema  
Scoring engine  
Recruiter review UI  
Approved outreach  
Email, SMS, ATS, or task system sync  

## Project files

app.py  
scoring.py  
sample_candidates.csv  
requirements.txt  
README.md  

## Requirements

This app uses Python and Streamlit.

Recommended Python version: Python 3.9 or newer

The only required Python package is Streamlit.

## How to run the app locally

First, open Terminal and move into the project folder:

    cd clove-recruiting-agent

Create a virtual environment:

    python3 -m venv .venv

Activate the virtual environment:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Run the app:

    streamlit run app.py

After running the command, Streamlit will show a local URL such as:

    http://localhost:8501

Open that URL in your browser.

## How to stop the app

In the Terminal window where Streamlit is running, press:

    Control + C

## How to install Streamlit manually

If the requirements file is not used, Streamlit can be installed directly:

    pip install streamlit

Then run:

    streamlit run app.py

## Future production improvements

A production version could add:

- Indeed or Manatal API integration
- Recruiter authentication
- Candidate source tracking
- Configurable scoring weights
- Audit logs for recruiter actions
- Email or SMS sending after recruiter approval
- ATS sync for outreach status and follow-up tasks
- Feedback loops based on recruiter edits and hiring outcomes

## Summary

This is intended as a small working sample, not a full production recruiting system. The prototype demonstrates scoring logic, recruiter review flow, outreach drafting, and how the workflow could later connect to Indeed, Manatal, Google Sheets, or another recruiting source of truth.
