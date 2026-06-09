# def score_chunk(chunk, similarity):
#     score = similarity

#     if any(char.isdigit() for char in chunk):
#         score += 0.3

#     keywords = ["mm", "rpm", "m/min", "feed", "depth", "cutting speed"]
#     if any(k in chunk.lower() for k in keywords):
#         score += 0.3

#     if len(chunk) < 80:
#         score -= 0.2

#     return score


import re


# =========================================================
#  MACHINING KEYWORDS
# =========================================================

TECHNICAL_KEYWORDS = [

    "rpm",
    "feed",
    "feed rate",
    "cutting speed",
    "depth of cut",
    "surface finish",
    "surface roughness",
    "coolant",
    "tolerance",
    "gd&t",
    "insert",
    "tool",
    "carbide",
    "end mill",
    "face mill",
    "drill",
    "cnc",
    "machining",
    "m/min",
    "mm/rev",
    "mm/tooth",
    "spindle speed"

]


# =========================================================
#  NUMERIC VALUE CHECK
# =========================================================

def contains_numeric_data(chunk):

    patterns = [

        r"\d+\s?rpm",
        r"\d+\s?mm",
        r"\d+\s?m/min",
        r"\d+\s?mm/rev",
        r"\d+\s?mm/tooth",
        r"\d+\.\d+",
        r"\d+"

    ]

    chunk_lower = chunk.lower()

    return any(

        re.search(p, chunk_lower)

        for p in patterns

    )


# =========================================================
#  MAIN SCORER
# =========================================================

def score_chunk(chunk, similarity):

    score = similarity

    chunk_lower = chunk.lower()

    # =========================================================
    #  NUMERIC TECHNICAL DATA BOOST
    # =========================================================

    if contains_numeric_data(chunk):

        score += 0.35

    # =========================================================
    #  TECHNICAL KEYWORD BOOST
    # =========================================================

    keyword_matches = 0

    for keyword in TECHNICAL_KEYWORDS:

        if keyword in chunk_lower:

            keyword_matches += 1

    score += min(keyword_matches * 0.08, 0.5)

    # =========================================================
    #  QUALITY BOOST
    # =========================================================

    word_count = len(chunk.split())

    if 80 <= word_count <= 400:

        score += 0.2

    # =========================================================
    #  PENALIZE VERY SMALL CHUNKS
    # =========================================================

    if word_count < 40:

        score -= 0.3

    # =========================================================
    #  PENALIZE NAVIGATION-LIKE CHUNKS
    # =========================================================

    low_quality_words = [

        "cookie",
        "privacy policy",
        "sign up",
        "login",
        "subscribe",
        "advertisement"

    ]

    if any(w in chunk_lower for w in low_quality_words):

        score -= 0.5

    return score