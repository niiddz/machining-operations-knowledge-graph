


from config import tavily


# =========================================================
#  GET URLS FROM TAVILY
# =========================================================

def get_urls(query):

    try:

        print("\n SEARCHING WEB...")

        response = tavily.search(
    query=query,
    max_results=5,
    search_depth="basic"
)

        results = response.get("results", [])

        urls = []

        for r in results:

            url = r.get("url", "")

            title = r.get("title", "")

            content = r.get("content", "")

            # SKIP EMPTY URLS
            if not url:
                continue

            #  FILTER BAD URLS
            if not is_valid_url(url):
                continue

            #  MACHINING RELEVANCE CHECK
            combined_text = f"{title} {content}".lower()

            machining_keywords = [

                "machining",
                "milling",
                "turning",
                "drilling",
                "cnc",
                "cutting",
                "tool",
                "feed",
                "speed",
                "tolerance",
                "manufacturing",
                "surface finish",
                "insert",
                "carbide"

            ]

            if any(k in combined_text for k in machining_keywords):

                urls.append(url)

        #  REMOVE DUPLICATES
        unique_urls = list(dict.fromkeys(urls))

        print(f"\n FILTERED URL COUNT: {len(unique_urls)}")

        return unique_urls

    except Exception as e:

        print("Tavily Search Error:", e)

        return []


# =========================================================
#  URL FILTERING
# =========================================================

def is_valid_url(url):

    blocked = [

        #  SOCIAL / LOW QUALITY
        "youtube",
        "youtu.be",
        "facebook",
        "instagram",
        "twitter",
        "x.com",
        "linkedin",
        "quora",
        "reddit",
        "scribd",
        "pinterest",

        #  SHOPPING
        "amazon",
        "flipkart",
        "ebay",

        #  FILE TYPES
        ".pdf",
        ".jpg",
        ".png",
        ".jpeg",
        ".zip",

        #  LOW VALUE PAGES
        "login",
        "signup",
        "register",
        "privacy-policy",
        "terms-of-service"

    ]

    url = url.lower()

    return not any(b in url for b in blocked)