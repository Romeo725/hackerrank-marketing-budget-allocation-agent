def evidence_present(text):

    keywords = [
        "CPA",
        "CTR",
        "conversion",
        "return rate"
    ]

    return any(
        k.lower() in text.lower()
        for k in keywords
    )