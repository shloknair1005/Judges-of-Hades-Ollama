from supabase import create_client
from config import SUPERBASE_URL, SUPERBASE_KEY

client = create_client(SUPERBASE_URL, SUPERBASE_KEY)

def save_decision(state: dict) -> int:
    res = client.table("decisions").insert({
        "problem": state["problem"],
        "sales": state["sales"],
        "operations": state["operations"],
        "finance": state["finance"],
        "final_decision": state["final_decision"]
    }).execute()

    return res.data[0]["id"]

def save_feedback(decision_id: int, preferred_agent: str):
    res = client.table("decisions") \
        .update({"preferred_agent": preferred_agent}) \
        .eq("id", decision_id) \
        .execute()
