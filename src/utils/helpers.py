"""Helper utilities for mimo-study-buddy."""
import re
import json


def extract_subject(question: str) -> str:
    """Auto-detect subject from question text."""
    subject_keywords = {
        "Mathematics": ["equation", "solve", "calculate", "integral", "derivative", "x="],
        "Physics": ["force", "velocity", "energy", "acceleration", "gravity"],
        "Chemistry": ["molecule", "reaction", "bond", "atom", "pH"],
        "Biology": ["cell", "DNA", "protein", "evolution", "organism"],
        "History": ["war", "century", "revolution", "empire", "dynasty"],
        "Literature": ["novel", "author", "poem", "metaphor", "theme"],
        "Computer Science": ["algorithm", "data structure", "function", "class"],
    }
    lower_q = question.lower()
    for subject, keywords in subject_keywords.items():
        if any(kw.lower() in lower_q for kw in keywords):
            return subject
    return "General"


def format_steps(steps: list) -> str:
    """Format step-by-step solutions for display."""
    if not steps:
        return "No steps available."
    result = []
    for i, step in enumerate(steps, 1):
        if isinstance(step, dict):
            result.append(f"**Step {i}:** {step.get('explanation', '')}")
            if step.get('formula_if_any'):
                result.append(f"  📐 `{step['formula_if_any']}`")
        else:
            result.append(f"**Step {i}:** {step}")
    return "\n".join(result)


def estimate_difficulty(question: str) -> str:
    """Estimate question difficulty based on length and complexity."""
    word_count = len(question.split())
    has_complex_terms = bool(re.search(
        r'integral|derivative|quantum|theorem|hypothesis|synthesis', question, re.I))
    if word_count > 50 or has_complex_terms:
        return "Hard"
    elif word_count > 20:
        return "Medium"
    return "Easy"


def parse_json_safe(text: str) -> dict:
    """Safely parse JSON from potentially markdown-wrapped text."""
    cleaned = re.sub(r'```json?\s*', '', text)
    cleaned = re.sub(r'```\s*$', '', cleaned)
    try:
        return json.loads(cleaned.strip())
    except json.JSONDecodeError:
        return {"raw_text": text}
