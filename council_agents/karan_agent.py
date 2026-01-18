from llms.hf_client import call_hf
from config import SALES_MODEL


def sales_agent(state: dict) -> dict:
    prompt = f"""
You are a Sales Strategist.
Give ONE clear recommendation for this problem.

Problem: {state['problem']}

Recommendation:"""

    response = call_hf(SALES_MODEL, prompt)
    state["sales"] = response  # Make sure key is "sales"
    return state