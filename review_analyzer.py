from textblob import TextBlob


def normalize_rating(row):
    """
    Convert all ratings to a 5-point scale.
    Booking.com ratings are out of 10.
    Airbnb and Google ratings are already out of 5.
    """

    if row["rating_scale"] == 10:
        return round((row["rating_raw"] / 10) * 5, 2)

    return row["rating_raw"]


def get_sentiment(text):

    score = TextBlob(str(text)).sentiment.polarity

    if score > 0.1:
        return "Positive"

    elif score < -0.1:
        return "Negative"

    return "Neutral"


THEMES = {
    "Pool Cleanliness": [
        "pool",
        "swimming pool"
    ],

    "Heating Issues": [
        "heating",
        "heater",
        "hot water"
    ],

    "Check-in Delay": [
        "check in",
        "check-in",
        "late arrival"
    ],

    "Housekeeping": [
        "clean",
        "cleanliness",
        "dirty",
        "housekeeping"
    ],

    "Communication": [
        "communication",
        "responsive",
        "response",
        "reply"
    ],

    "WiFi": [
        "wifi",
        "internet"
    ],

    "Food": [
        "food",
        "breakfast",
        "cook"
    ],

    "Amenities": [
        "amenities"
    ]
}


def detect_theme(review):

    review = str(review).lower()

    found_themes = []

    for theme, keywords in THEMES.items():

        for keyword in keywords:

            if keyword in review:
                found_themes.append(theme)
                break

    if not found_themes:
        return "Other"

    return ", ".join(found_themes)