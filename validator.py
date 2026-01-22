REQUIRED_SECTIONS = ["ANALOGY:", "EXPLANATION:", "EXAMPLE:", "CHECK:"]

def validate_output(text: str) -> dict:
    missing = [sec for sec in REQUIRED_SECTIONS if sec not in text]

    return {
        "is_valid": len(missing) == 0,
        "missing_sections": missing
    }
