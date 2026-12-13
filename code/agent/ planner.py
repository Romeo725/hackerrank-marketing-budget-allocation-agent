# agent/planner.py

def analyse_creative(asset):

    prompt = f"""
    Review this ad creative.

    Identify:
    - strengths
    - weaknesses
    - CTA quality
    - audience relevance

    Return JSON.
    """

    return llm.invoke(prompt)