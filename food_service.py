def get_famous_food(place, destination):
    place = (place or "").lower()

    # 🌊 Beach places
    if "beach" in place:
        return [
            "Grilled seafood",
            "Prawn curry",
            "Fish thali",
            "Beach shack snacks"
        ]

    # 🛍️ Market places
    if "market" in place or "flea" in place:
        return [
            "Street momos",
            "Chaat",
            "Fresh coconut water",
            "Local sweets"
        ]

    # 🌃 Night club / bar
    if "club" in place or "bar" in place or "night" in place:
        return [
            "Cocktails",
            "Finger foods",
            "Barbecue platters",
            "Mocktails"
        ]

    # 🏰 Fort / historical places
    if "fort" in place or "palace" in place:
        return [
            "Traditional thali",
            "Local sweets",
            "Spiced tea",
            "Regional curries"
        ]

    # 🕌 Monument / temple
    if "temple" in place or "mahal" in place:
        return [
            "Local sweets",
            "Prasadam",
            "Traditional snacks"
        ]

    # ☕ Cafe
    if "cafe" in place or "coffee" in place:
        return [
            "Freshly brewed coffee",
            "Pastries",
            "Sandwiches",
            "Desserts"
        ]

    # 🌆 Default fallback
    return [
        "Local specialty dish",
        "Regional cuisine",
        "Street food"
    ]