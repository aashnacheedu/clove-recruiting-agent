from typing import Dict, List

def score_location(commute_minutes: int) -> int:
    if commute_minutes <= 15:
        return 25
    if commute_minutes <= 25:
        return 18
    if commute_minutes <= 30:
        return 10
    return 0

def score_dental_experience(years: float) -> int:
    if years >= 2:
        return 30
    if years >= 1:
        return 20
    if years > 0:
        return 10
    return 0

def score_tenure(months: int) -> int:
    if months >= 18:
        return 20
    if months >= 12:
        return 12
    return 5

def score_technical_skills(skills: str) -> int:
    keywords = [
        "open dental",
        "dentrix",
        "insurance",
        "scheduling",
        "phones",
        "patient intake",
        "billing",
        "google sheets",
        "crm",
        "email",
    ]

    normalized_skills = skills.lower()
    matched = [skill for skill in keywords if skill in normalized_skills]

    return min(15, len(matched) * 3)

def score_service_fit(front_desk_years: float, notes: str) -> int:
    notes_lower = notes.lower()

    score = 0

    if front_desk_years >= 3:
        score += 6
    elif front_desk_years >= 1:
        score += 4

    if "patient" in notes_lower or "front desk" in notes_lower:
        score += 2

    if "strong" in notes_lower:
        score += 2

    return min(10, score)

def recommendation_for_score(total_score: int, commute_minutes: int) -> str:
    if commute_minutes > 30:
        return "Not recommended: commute exceeds 30 minutes"
    if total_score >= 85:
        return "Strong fit: prioritize outreach"
    if total_score >= 70:
        return "Good fit: recruiter review"
    if total_score >= 55:
        return "Possible fit: review if pipeline is thin"
    return "Do not prioritize"

def score_candidate(candidate: Dict) -> Dict:
    commute_minutes = int(candidate["commute_minutes"])
    dental_years = float(candidate["dental_experience_years"])
    tenure_months = int(candidate["tenure_months"])
    front_desk_years = float(candidate["front_desk_experience_years"])

    location_score = score_location(commute_minutes)
    dental_score = score_dental_experience(dental_years)
    tenure_score = score_tenure(tenure_months)
    technical_score = score_technical_skills(candidate["technical_skills"])
    service_score = score_service_fit(front_desk_years, candidate["notes"])

    total_score = (
        location_score
        + dental_score
        + tenure_score
        + technical_score
        + service_score
    )

    return {
        **candidate,
        "location_score": location_score,
        "dental_score": dental_score,
        "tenure_score": tenure_score,
        "technical_score": technical_score,
        "service_score": service_score,
        "total_score": total_score,
        "recommendation": recommendation_for_score(total_score, commute_minutes),
    }

def rank_candidates(candidates: List[Dict]) -> List[Dict]:
    scored = [score_candidate(candidate) for candidate in candidates]
    return sorted(scored, key=lambda item: item["total_score"], reverse=True)

def generate_outreach(candidate: Dict, office_location: str, role: str) -> str:
    return (
        f"Hi {candidate['candidate_name']},\n\n"
        f"I came across your background and thought you could be a strong fit for "
        f"Clove Dental's {role} role near {office_location}. Your background in "
        f"{candidate['technical_skills']} stood out for a patient-facing front office role.\n\n"
        f"We are looking for someone who can help support scheduling, patient communication, "
        f"and day-to-day office flow. Would you be open to a quick conversation this week?\n\n"
        f"Best,\n"
        f"Clove Dental Recruiting Team"
    )