import os, httpx

def local_reply(message: str) -> str:
    m = message.lower()
    if any(x in m for x in ["hello", "hi", "hey"]):
        return "Hi! I'm PlanWise AI. Tell me your team size, budget, usage and goal, and I'll help you choose a plan."
    if "price" in m or "cost" in m:
        return "The simulated prices are Starter $9, Growth $29, Pro $59 and Business $99 per month."
    if "compare" in m or "difference" in m:
        return "Starter is for individuals, Growth for small teams, Pro for advanced automation and reporting, and Business for larger teams needing governance such as SSO and audit logs."
    if "upgrade" in m:
        return "The upgrade path is Starter → Growth → Pro → Business. Upgrade when team size, usage, automation, reporting or governance needs grow."
    if "growth" in m:
        return "Growth is $29/month and suits small teams needing analytics, integrations and priority support."
    if "pro" in m:
        return "Pro is $59/month and adds automation, advanced reporting, unlimited projects and support for up to 25 users."
    if "business" in m:
        return "Business is $99/month and adds larger-team capacity, SSO, audit logs, custom roles and dedicated support."
    return "I can help you choose a plan. Try: 'I have 8 users, a $40 budget, medium usage, and need analytics.'"

async def llm_reply(message, history):
    if os.getenv("LLM_ENABLED", "false").lower() != "true" or not os.getenv("OPENAI_API_KEY"):
        return local_reply(message)
    prompt = "You are PlanWise AI. Only discuss these simulated plans: Starter $9, Growth $29, Pro $59, Business $99 monthly. Be concise and explain trade-offs. Never invent prices."
    messages = [{"role":"system","content":prompt}] + history[-8:] + [{"role":"user","content":message}]
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.post("https://api.openai.com/v1/chat/completions", headers={"Authorization":f"Bearer {os.environ['OPENAI_API_KEY']}"}, json={"model":os.getenv("OPENAI_MODEL","gpt-4o-mini"),"messages":messages,"temperature":0.2})
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
    except Exception:
        return local_reply(message)
