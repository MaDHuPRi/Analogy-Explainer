import subprocess
import json

def call_ollama(system_prompt: str, user_prompt: str, model: str = "llama3.1"):
    prompt = f"""
<System>
{system_prompt}
</System>

<User>
{user_prompt}
</User>
"""

    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt,
        text=True,
        capture_output=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout.strip()
