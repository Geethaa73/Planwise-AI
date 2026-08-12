PLAN_ORDER = ["starter", "growth", "pro", "business"]
PLAN_PRICES = {"starter": 9, "growth": 29, "pro": 59, "business": 99}
PLAN_USERS = {"starter": 1, "growth": 10, "pro": 25, "business": 100}

def recommend(data, plans):
    scores = {p.code: 0.0 for p in plans}
    reasons = {p.code: [] for p in plans}
    for p in plans:
        if data.team_size <= p.max_users:
            scores[p.code] += 30
            reasons[p.code].append(("Team-size fit", f"Supports your {data.team_size}-user team."))
        else:
            scores[p.code] -= min(30, (data.team_size - p.max_users) * 2)
        if p.price <= data.monthly_budget:
            scores[p.code] += 25
            reasons[p.code].append(("Budget fit", f"${p.price:g}/month is within your ${data.monthly_budget:g} budget."))
        else:
            gap = p.price - data.monthly_budget
            scores[p.code] -= min(25, gap / 2)
        if data.usage == "light":
            if p.code == "starter": scores[p.code] += 20
            if p.code in ("pro", "business"): scores[p.code] -= 3
        elif data.usage == "medium":
            if p.code == "growth": scores[p.code] += 20
            if p.code == "pro": scores[p.code] += 10
        else:
            if p.code == "pro": scores[p.code] += 20
            if p.code == "business": scores[p.code] += 25
        if data.goal == "basics" and p.code == "starter": scores[p.code] += 15
        if data.goal == "analytics" and p.code in ("growth", "pro"): scores[p.code] += 15
        if data.goal == "collaboration" and p.code in ("growth", "pro", "business"): scores[p.code] += 10
        if data.goal == "automation" and p.code in ("pro", "business"): scores[p.code] += 20
        if data.support == "community" and p.code == "starter": scores[p.code] += 10
        if data.support == "priority" and p.code in ("growth", "pro"): scores[p.code] += 10
        if data.support == "dedicated" and p.code == "business": scores[p.code] += 20
    best_code = max(scores, key=scores.get)
    best = next(p for p in plans if p.code == best_code)
    score = max(55, min(98, round(55 + scores[best_code] / 1.45)))
    best_reasons = reasons[best_code][:3]
    if not best_reasons:
        best_reasons = [("Overall fit", "This tier is the closest match across your requirements.")]
    idx = PLAN_ORDER.index(best_code)
    alternatives = []
    for code in PLAN_ORDER:
        if code != best_code:
            p = next(x for x in plans if x.code == code)
            alternatives.append(p)
    if best_code == "starter": hint = "Upgrade to Growth when you need more users, analytics or integrations."
    elif best_code == "growth": hint = "Move to Pro when automation, advanced reporting or a larger team becomes important."
    elif best_code == "pro": hint = "Move to Business when you need SSO, audit logs, custom roles or a larger team."
    else: hint = "Business is the highest simulated tier; consider custom enterprise requirements later."
    return {"plan": serialize(best), "score": score, "reasons": [{"title":a,"detail":b} for a,b in best_reasons], "alternatives":[serialize(x) for x in alternatives[:3]], "upgrade_hint":hint}

def serialize(p):
    return {"code":p.code,"name":p.name,"price":p.price,"tagline":p.tagline,"best_for":p.best_for,"max_users":p.max_users,"features":p.features.split(",")}
