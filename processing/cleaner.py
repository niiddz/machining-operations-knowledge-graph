# def clean_text(text):
#     return text[:5000]

import re


# =========================================================
#  MAIN CLEANER
# =========================================================

def clean_text(text):

    if not text:

        return ""

    # =========================================================
    #  REMOVE EXTRA SPACES
    # =========================================================

    text = re.sub(r"\s+", " ", text)

    # =========================================================
    #  REMOVE SPECIAL CHARACTERS
    # =========================================================

    text = re.sub(

        r"[^\w\s\-\.\,\:\;/()%°]",

        " ",

        text

    )

    # =========================================================
    # REMOVE REPEATED SPACES AGAIN
    # =========================================================

    text = re.sub(r"\s+", " ", text)

    # =========================================================
    #  REMOVE LOW VALUE WORDS
    # =========================================================

    garbage_words = [

        "cookie policy",
        "privacy policy",
        "terms of use",
        "sign up",
        "subscribe",
        "advertisement",
        "accept cookies",
        "all rights reserved"

    ]

    cleaned_lines = []

    for sentence in text.split("."):

        sentence_lower = sentence.lower()

        if not any(g in sentence_lower for g in garbage_words):

            cleaned_lines.append(sentence)

    cleaned_text = ". ".join(cleaned_lines)

    # =========================================================
    #  LIMIT LENGTH
    # =========================================================

    cleaned_text = cleaned_text[:15000]

    print(f"\n CLEANED TEXT LENGTH: {len(cleaned_text)}")

    return cleaned_text.strip()