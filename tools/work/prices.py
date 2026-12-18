"""Packages and prices for /prices/. Edit here, then run python3 tools/work/build.py.

Change prices here only; nothing else on the site repeats them.
"""

PACKAGES = [
    {
        "id": "site",
        "name": "Website",
        "price": "R14&nbsp;500",
        "unit": "once-off, from",
        "line": "A site designed from scratch for your business. Not a template with your logo on it.",
        "has": [
            "Five or six pages, made for phones first",
            "Your own look: type, colour and photos chosen for you",
            "Privacy page for POPIA",
            "We launch it with you and fix what you spot in the first month",
        ],
    },
    {
        "id": "both",
        "name": "Site <i>and</i> Receptionist",
        "price": "R14&nbsp;500",
        "unit": "once-off, from",
        "plus": "+ R950 a month",
        "line": "The website and Hillo Receptionist together. The R2&nbsp;500 setup is waived.",
        "has": [
            "Everything in Website",
            "Everything in Receptionist",
            "Book buttons on the site go straight to your WhatsApp",
            "No setup fee",
        ],
        "pick": True,
    },
    {
        "id": "rec",
        "name": "Receptionist",
        "price": "R950",
        "unit": "a month",
        "plus": "+ R2&nbsp;500 setup",
        "line": "Hillo Receptionist on your WhatsApp. It answers, books into your calendar and hands over to you.",
        "has": [
            "Answers questions in your words: prices, hours, areas",
            "Books, moves and cancels in your Google Calendar",
            "Hands anything personal over to you",
            "We change your prices and hours when you ask",
        ],
    },
]

FOUNDING = {
    "label": "Founding offer",
    "title": "The first five <i>get</i> it for less.",
    "text": "For our first five Receptionist clients: no setup fee, and R750 a month, locked for twelve months.",
    "cta": "Ask about a founding spot",
    "wa_text": "Hi Hillo, I'd like to ask about a founding spot for Hillo Receptionist.",
}

NOTES = [
    ("What does “from” mean?", "Most sites land at this price. A shop, a booking system or many more pages costs more, and we tell you before we start."),
    ("Is there a contract?", "The monthly fee runs month to month, except the founding price, which is locked for twelve months."),
    ("Do I have to take both?", "No. Each works on its own. Together they cost less, because the setup is waived."),
]
