from prompt import SYSTEM_PROMPT
from llm_client import call_ollama
from validator import validate_output

def build_user_prompt(topic: str, level: str = "beginner") -> str:
    topic = (topic or "").strip()
    level = (level or "beginner").strip().lower()

    return f"""Explain this topic: {topic}
Audience level: {level}

Constraints:
- Start with a simple analogy.
- Then explain the actual concept clearly.
- Keep it accurate and avoid hallucinating specifics; if unsure, say so.
"""

def explain(topic: str, level: str = "beginner") -> dict:
    user_prompt = build_user_prompt(topic, level)
    response = call_ollama(SYSTEM_PROMPT, user_prompt)

    validation = validate_output(response)

    return {
        "topic": topic,
        "level": level,
        "response": response,
        "valid": validation["is_valid"],
        "missing_sections": validation["missing_sections"]
    }
