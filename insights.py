def get_recommendation(issue):

    recommendations = {

        "Pool Cleanliness":
        "Increase pool cleaning frequency and conduct weekly inspections.",

        "Heating Issues":
        "Inspect heaters and hot water systems immediately.",

        "Check-in Delay":
        "Improve caretaker scheduling and arrival coordination.",

        "Housekeeping":
        "Implement housekeeping quality audits and checklists.",

        "Communication":
        "Improve guest communication and response times.",

        "WiFi":
        "Upgrade internet infrastructure or change provider.",

        "Food":
        "Review food quality and standardize meal preparation.",

        "Amenities":
        "Inspect and maintain amenities regularly."
    }

    return recommendations.get(
        issue,
        "Monitor the issue and collect more guest feedback."
    )


def get_priority(count):

    if count > 5:
        return "🔴 High"

    elif count >= 3:
        return "🟠 Medium"

    return "🟢 Low"