
import os
import re
import httpx


# =========================================================
# PLAN DATA
# =========================================================

PLANS = {
    "starter": {
        "name": "Starter",
        "price": 9,
        "max_users": 3,
        "best_for": "Individuals and very small teams",
        "features": [
            "Basic project management",
            "Core analytics",
            "Community support"
        ]
    },
    "growth": {
        "name": "Growth",
        "price": 29,
        "max_users": 10,
        "best_for": "Small teams",
        "features": [
            "Advanced analytics",
            "Integrations",
            "Priority support"
        ]
    },
    "pro": {
        "name": "Pro",
        "price": 59,
        "max_users": 25,
        "best_for": "Growing teams",
        "features": [
            "Automation",
            "Advanced reporting",
            "Unlimited projects",
            "Priority support"
        ]
    },
    "business": {
        "name": "Business",
        "price": 99,
        "max_users": 100,
        "best_for": "Larger organizations",
        "features": [
            "SSO",
            "Audit logs",
            "Custom roles",
            "Dedicated support"
        ]
    }
}


# =========================================================
# EXTRACT TEAM SIZE
# =========================================================

def extract_team_size(message: str):
    patterns = [
        r"team\s*(?:size|of)?\s*(\d+)",
        r"(\d+)\s*(?:people|users|members|employees)",
        r"(\d+)\s*(?:person|persons)"
    ]

    for pattern in patterns:
        match = re.search(pattern, message.lower())

        if match:
            return int(match.group(1))

    return None


# =========================================================
# EXTRACT BUDGET
# =========================================================

def extract_budget(message: str):
    patterns = [
        r"\$(\d+(?:\.\d+)?)",
        r"budget\s*(?:of|is|:)?\s*\$?(\d+(?:\.\d+)?)",
        r"(\d+(?:\.\d+)?)\s*(?:dollars|usd)"
    ]

    for pattern in patterns:
        match = re.search(pattern, message.lower())

        if match:
            return float(match.group(1))

    return None


# =========================================================
# EXTRACT USAGE
# =========================================================

def extract_usage(message: str):
    message = message.lower()

    if any(word in message for word in [
        "heavy",
        "high usage",
        "large usage",
        "intensive"
    ]):
        return "heavy"

    if any(word in message for word in [
        "medium",
        "moderate",
        "normal"
    ]):
        return "medium"

    if any(word in message for word in [
        "light",
        "low usage",
        "small usage"
    ]):
        return "light"

    return None


# =========================================================
# EXTRACT GOAL
# =========================================================

def extract_goal(message: str):
    message = message.lower()

    if any(word in message for word in [
        "analytics",
        "analysis",
        "reporting",
        "reports"
    ]):
        return "analytics"

    if any(word in message for word in [
        "automation",
        "automate",
        "workflow"
    ]):
        return "automation"

    if any(word in message for word in [
        "collaboration",
        "collaborate",
        "teamwork"
    ]):
        return "collaboration"

    if any(word in message for word in [
        "basic",
        "basics",
        "simple"
    ]):
        return "basics"

    return None


# =========================================================
# EXTRACT SUPPORT REQUIREMENT
# =========================================================

def extract_support(message: str):
    message = message.lower()

    if any(word in message for word in [
        "dedicated support",
        "dedicated",
        "account manager"
    ]):
        return "dedicated"

    if any(word in message for word in [
        "priority support",
        "priority"
    ]):
        return "priority"

    if any(word in message for word in [
        "community support",
        "community"
    ]):
        return "community"

    return None


# =========================================================
# RECOMMEND PLAN
# =========================================================

def recommend_plan(
    team_size=None,
    budget=None,
    usage=None,
    goal=None,
    support=None
):
    scores = {
        "starter": 0,
        "growth": 0,
        "pro": 0,
        "business": 0
    }

    reasons = []

    # -----------------------------------------------------
    # TEAM SIZE
    # -----------------------------------------------------

    if team_size is not None:

        if team_size <= 3:
            scores["starter"] += 4

        elif team_size <= 10:
            scores["growth"] += 5
            scores["pro"] += 2

        elif team_size <= 25:
            scores["pro"] += 5
            scores["business"] += 2

        else:
            scores["business"] += 6


    # -----------------------------------------------------
    # BUDGET
    # -----------------------------------------------------

    if budget is not None:

        for code, plan in PLANS.items():

            if plan["price"] <= budget:
                scores[code] += 2

        if budget < 29:
            scores["starter"] += 5

        elif budget < 59:
            scores["growth"] += 5

        elif budget < 99:
            scores["pro"] += 5

        else:
            scores["business"] += 5


    # -----------------------------------------------------
    # USAGE
    # -----------------------------------------------------

    if usage == "light":

        scores["starter"] += 3
        scores["growth"] += 2

    elif usage == "medium":

        scores["growth"] += 3
        scores["pro"] += 3

    elif usage == "heavy":

        scores["pro"] += 5
        scores["business"] += 4

        reasons.append(
            "Your heavy usage makes the Pro or Business plan more suitable."
        )


    # -----------------------------------------------------
    # GOAL
    # -----------------------------------------------------

    if goal == "analytics":

        scores["growth"] += 3
        scores["pro"] += 4

        reasons.append(
            "Your analytics requirement is better supported by Growth or Pro."
        )

    elif goal == "automation":

        scores["pro"] += 5
        scores["business"] += 4

        reasons.append(
            "Your automation requirement strongly favors Pro or Business."
        )

    elif goal == "collaboration":

        scores["growth"] += 3
        scores["pro"] += 3

    elif goal == "basics":

        scores["starter"] += 4


    # -----------------------------------------------------
    # SUPPORT
    # -----------------------------------------------------

    if support == "community":

        scores["starter"] += 2

    elif support == "priority":

        scores["growth"] += 3
        scores["pro"] += 3

    elif support == "dedicated":

        scores["business"] += 6

        reasons.append(
            "Your need for dedicated support makes Business the strongest option."
        )


    # -----------------------------------------------------
    # FIND BEST PLAN
    # -----------------------------------------------------

    best_code = max(
        scores,
        key=scores.get
    )

    best_plan = PLANS[best_code]

    return best_code, best_plan, scores, reasons


# =========================================================
# CONVERSATIONAL LOCAL REPLY
# =========================================================

def local_reply(message: str) -> str:

    text = message.lower().strip()


    # -----------------------------------------------------
    # GREETING
    # -----------------------------------------------------

    if text in [
        "hi",
        "hello",
        "hey",
        "hi there",
        "hello there"
    ]:
        return (
            "Hi! I'm PlanWise AI. "
            "Tell me your team size, budget, usage and goal, "
            "and I'll help you choose a plan."
        )


    # -----------------------------------------------------
    # EXTRACT USER REQUIREMENTS
    # -----------------------------------------------------

    team_size = extract_team_size(message)
    budget = extract_budget(message)
    usage = extract_usage(message)
    goal = extract_goal(message)
    support = extract_support(message)


    # -----------------------------------------------------
    # PLAN RECOMMENDATION REQUEST
    # -----------------------------------------------------

    recommendation_words = [
        "recommend",
        "which plan",
        "best plan",
        "should i choose",
        "suitable plan",
        "choose a plan",
        "what plan",
        "help me choose"
    ]

    has_requirements = any([
        team_size is not None,
        budget is not None,
        usage is not None,
        goal is not None,
        support is not None
    ])


    if (
        any(word in text for word in recommendation_words)
        or has_requirements
    ):

        # If the user gave nothing useful, ask questions.
        if not has_requirements:

            return (
                "I'd be happy to recommend a plan. "
                "Please tell me your team size, monthly budget, "
                "usage level and main goal."
            )


        best_code, plan, scores, reasons = recommend_plan(
            team_size=team_size,
            budget=budget,
            usage=usage,
            goal=goal,
            support=support
        )


        # -------------------------------------------------
        # BUILD EXPLANATION
        # -------------------------------------------------

        response = (
            f"Based on what you've told me, I recommend the "
            f"**{plan['name']} plan** at ${plan['price']}/month.\n\n"
        )


        response += "Here's why:\n"


        if team_size is not None:

            response += (
                f"• **Team size:** {team_size} users — "
                f"{plan['name']} supports up to "
                f"{plan['max_users']} users.\n"
            )


        if budget is not None:

            if plan["price"] <= budget:

                response += (
                    f"• **Budget:** ${budget:.0f}/month — "
                    f"the plan fits within your budget.\n"
                )

            else:

                response += (
                    f"• **Budget:** ${budget:.0f}/month — "
                    f"this plan is above your current budget, "
                    f"so Growth may be a better cost-conscious option.\n"
                )


        if usage is not None:

            response += (
                f"• **Usage:** {usage} usage — "
                f"the plan provides suitable capacity for this level.\n"
            )


        if goal is not None:

            response += (
                f"• **Goal:** {goal} — "
                f"the plan includes features that support this goal.\n"
            )


        if support is not None:

            response += (
                f"• **Support:** {support} support is available "
                f"at this plan level.\n"
            )


        if reasons:

            response += "\n**Key consideration:**\n"

            response += (
                "• " + reasons[0] + "\n"
            )


        response += "\n**Key features:**\n"

        for feature in plan["features"]:

            response += (
                f"• {feature}\n"
            )


        # -------------------------------------------------
        # ALTERNATIVE
        # -------------------------------------------------

        if best_code == "starter":

            alternative = PLANS["growth"]

        elif best_code == "growth":

            alternative = PLANS["pro"]

        elif best_code == "pro":

            alternative = PLANS["business"]

        else:

            alternative = PLANS["pro"]


        response += (
            f"\n**Alternative:** "
            f"{alternative['name']} at "
            f"${alternative['price']}/month may be worth considering "
            f"if your team or usage grows."
        )


        return response


    # -----------------------------------------------------
    # PRICE
    # -----------------------------------------------------

    if any(word in text for word in [
        "price",
        "cost",
        "pricing",
        "how much"
    ]):

        return (
            "Our simulated plans are:\n\n"
            "• Starter — $9/month\n"
            "• Growth — $29/month\n"
            "• Pro — $59/month\n"
            "• Business — $99/month\n\n"
            "If you tell me your team size and budget, "
            "I can recommend the best option."
        )


    # -----------------------------------------------------
    # COMPARE
    # -----------------------------------------------------

    if any(word in text for word in [
        "compare",
        "comparison",
        "difference"
    ]):

        return (
            "**Plan comparison:**\n\n"
            "• **Starter — $9:** Individuals and very small teams.\n"
            "• **Growth — $29:** Small teams needing analytics, "
            "integrations and priority support.\n"
            "• **Pro — $59:** Growing teams needing automation, "
            "advanced reporting and unlimited projects.\n"
            "• **Business — $99:** Larger organizations needing "
            "SSO, audit logs, custom roles and dedicated support."
        )


    # -----------------------------------------------------
    # UPGRADE
    # -----------------------------------------------------

    if "upgrade" in text:

        return (
            "The recommended upgrade path is:\n\n"
            "Starter → Growth → Pro → Business\n\n"
            "Upgrade when your team size, usage, automation, "
            "reporting or governance requirements increase."
        )


    # -----------------------------------------------------
    # SPECIFIC PLAN QUESTIONS
    # -----------------------------------------------------

    if "starter" in text:

        return (
            "**Starter — $9/month**\n\n"
            "Best for individuals and very small teams. "
            "It includes basic project management, core analytics "
            "and community support."
        )


    if "growth" in text:

        return (
            "**Growth — $29/month**\n\n"
            "Best for small teams. It provides advanced analytics, "
            "integrations and priority support for teams of up to "
            "10 users."
        )


    if "pro" in text:

        return (
            "**Pro — $59/month**\n\n"
            "Best for growing teams. It adds automation, "
            "advanced reporting, unlimited projects and "
            "priority support for up to 25 users."
        )


    if "business" in text:

        return (
            "**Business — $99/month**\n\n"
            "Best for larger organizations. It adds SSO, "
            "audit logs, custom roles and dedicated support "
            "for larger teams."
        )


    # -----------------------------------------------------
    # DEFAULT
    # -----------------------------------------------------

    return (
        "I can help you choose a plan. For example, try:\n\n"
        "\"I have 10 users, a $50 budget, heavy usage, "
        "and I need analytics. Which plan should I choose?\""
    )


# =========================================================
# OPTIONAL LLM
# =========================================================

async def llm_reply(message, history):

    # If LLM is disabled, use our local intelligent engine.
    if (
        os.getenv("LLM_ENABLED", "false").lower() != "true"
        or not os.getenv("OPENAI_API_KEY")
    ):
        return local_reply(message)


    prompt = """
You are PlanWise AI, a pricing recommendation assistant.

Only discuss these simulated plans:

Starter - $9/month
Growth - $29/month
Pro - $59/month
Business - $99/month

Your job is to help users choose a plan based on:
- team size
- monthly budget
- usage
- goals
- support requirements

Be concise and explain your reasoning.

Never invent prices or features.

If the user provides enough information, recommend a specific plan.
"""


    messages = [
        {
            "role": "system",
            "content": prompt
        }
    ] + history[-8:] + [
        {
            "role": "user",
            "content": message
        }
    ]


    try:

        async with httpx.AsyncClient(
            timeout=20
        ) as client:

            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization":
                        f"Bearer {os.environ['OPENAI_API_KEY']}",
                    "Content-Type":
                        "application/json"
                },
                json={
                    "model":
                        os.getenv(
                            "OPENAI_MODEL",
                            "gpt-4o-mini"
                        ),
                    "messages":
                        messages,
                    "temperature":
                        0.2
                }
            )


            response.raise_for_status()


            return (
                response
                .json()["choices"][0]["message"]["content"]
            )


    except Exception:

        # Always fall back to the local engine.
        return local_reply(message)
