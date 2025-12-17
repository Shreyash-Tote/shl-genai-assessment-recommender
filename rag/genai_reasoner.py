import os

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


def generate_reason(job_description, assessment):
    """
    Generates a GenAI-based explanation if API key is available.
    Falls back to a deterministic explanation if not.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    # ✅ Fallback FIRST (most important)
    if not api_key or not OPENAI_AVAILABLE:
        return (
            f"This assessment is recommended because it evaluates "
            f"{', '.join(assessment['skills'])}, which are key requirements "
            f"for the given role described in the job description."
        )

    # ✅ GenAI path (only if key exists)
    client = OpenAI(api_key=api_key)

    prompt = f"""
You are an expert talent assessment advisor.

Job Description:
{job_description}

Assessment:
Name: {assessment['name']}
Type: {assessment['test_type']}
Skills: {', '.join(assessment['skills'])}

Explain clearly (2–3 sentences) why this assessment is suitable for the job.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )
        return response.choices[0].message.content.strip()

    except Exception:
        # ✅ Safety fallback (never crash)
        return (
            f"This assessment aligns well with the role as it measures "
            f"important skills such as {', '.join(assessment['skills'])} "
            f"required for success in the position."
        )
