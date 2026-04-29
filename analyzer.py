from utils import clean_text, repetition_with_lines

def analyze_resume(data, skills):
    data_clean = clean_text(data)

    score = 0
    max_score = 0
    results = {}

    for skill, weight in skills:
        max_score += weight

        if skill.lower() in data_clean:
            results[skill] = "Found"
            score += weight
        else:
            results[skill] = "Missing"

    final_score = round((score / max_score) * 100) if max_score else 0

    if final_score >= 75:
        status = "Strong"
    elif final_score >= 50:
        status = "Average"
    else:
        status = "Weak"

    found = [k for k, v in results.items() if v == "Found"]
    missing = [k for k, v in results.items() if v == "Missing"]

    repetition = repetition_with_lines(data_clean)

    return {
        "score": final_score,
        "status": status,
        "found": found,
        "missing": missing,
        "repetition": repetition
    }