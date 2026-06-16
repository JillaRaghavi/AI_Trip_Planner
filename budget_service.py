def get_budget_breakdown(budget, days):
    if days <= 0:
        raise ValueError("Days must be > 0")

    base = {
        "Budget": 1500,
        "Moderate": 4000,
        "Luxury": 9000
    }.get(budget, 3000)
    


    # return {
    #     "daily_budget": base,
    #     "stay": int(base * 0.4),
    #     "food": int(base * 0.3),
    #     "transport": int(base * 0.15),
    #     "activities": int(base * 0.   15)
    # }

def estimate_cost(budget, activity_type):
     if budget == "Budget":
        return "₹0 – ₹300"
     elif budget == "Moderate":
        return "₹300 – ₹1,000"
     else:
        return "₹1,500+"