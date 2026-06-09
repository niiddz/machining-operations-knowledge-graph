import os
import json
import csv
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

# =========================================================
# IMPORTS
# =========================================================

from retrieval.search import get_urls, is_valid_url
from retrieval.scraper import scrape_website
from processing.cleaner import clean_text
from processing.chunker import chunk_text
from ranking.reranker import get_top_chunks
from extraction.extractor import extract_knowledge

from utils.helpers import safe_update_set, merge_parameters
from utils.normalizer import normalize_key

# =========================================================
# STORE ALL OPERATIONS
# =========================================================

all_operations_data = []

# =========================================================
# CREATE OUTPUT DIRECTORY
# =========================================================

OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================================================
# USER INPUT
# =========================================================

user_input = sys.argv[1]

print("\n====================================")
print(" USER INPUT:", user_input)
print("====================================\n")

operations = user_input.split(",")

# =========================================================
# MAIN LOOP
# =========================================================

for op in operations:

    op = op.strip()

    print("\n================================================")
    print(f" PROCESSING OPERATION: {op}")
    print("================================================\n")

    final_data = []

    # =====================================================
    # IMPROVED QUERY
    # =====================================================

    query = f"""
{op}
machining parameters
tooling
tolerances
GD&T
surface finish
"""
    print("\n EXPANDED SEARCH QUERY:\n")
    print(query)

    # =====================================================
    # URL RETRIEVAL
    # =====================================================

    urls = [

        u for u in get_urls(query)

        if is_valid_url(u)
        and not u.lower().endswith(".pdf")

    ]

    unique_urls = list(dict.fromkeys(urls))

    print("\n TOTAL URLS FOUND:", len(unique_urls))

    # =====================================================
    # SCRAPING
    # =====================================================

    for idx, url in enumerate(unique_urls[:3], start=1):

        print("\n------------------------------------------------")
        print(f" URL {idx}: {url}")
        print("------------------------------------------------")

        try:

            content = scrape_website(url)

            if not content:

                print(" No content scraped")
                continue

        except Exception as e:

            print(" Scraping failed:", e)
            continue

        # =================================================
        # CLEANING
        # =================================================

        cleaned = clean_text(content)

        if len(cleaned.split()) < 80:

            print(" Low quality page skipped")
            continue

        print("\n CLEANED CONTENT PREVIEW:\n")
        print(cleaned[:500])

        # =================================================
        # CHUNKING
        # =================================================

        chunks = chunk_text(cleaned, size=300)

        if not chunks:

            print(" No chunks created")
            continue

        print(f"\n TOTAL CHUNKS CREATED: {len(chunks)}")

        # =================================================
        # RERANKING
        # =================================================

        try:

            top_chunks = get_top_chunks(
    chunks,
    query,
    top_k=12
)

        except Exception as e:

            print(" Reranking failed:", e)
            continue

        if not top_chunks:

            print(" No top chunks found")
            continue

        
        context = "\n".join(top_chunks)

        # prevent huge prompts
        context = context[:4000]
        print("\nTOP CHUNK PREVIEW:\n")

        print(
            context[:1500]
            .encode("ascii", errors="ignore")
            .decode()
        )

        # =================================================
        # CONTEXT VALIDATION
        # =================================================

        if not context.strip():

            print(f" Empty context for {op}")
            continue

        # =================================================
        # ENHANCED CONTEXT
        # =================================================

        enhanced_context = f"""

IMPORTANT EXTRACTION RULES:

1. Return clean industrial machining knowledge.
2. Avoid raw arrays.
3. Avoid nested JSON.
4. Return concise one-line values.
5. Do not repeat duplicate information.
6. Keep outputs client-friendly and professional.
7. Extract proper GD&T information if available.
8. Extract tolerances clearly.
9. Extract machining tools separately.
10. Extract only relevant machining knowledge.

CONTEXT:
{context}

"""

        # =================================================
        # LLM EXTRACTION
        # =================================================

        try:

            print(f"\n EXTRACTING FROM SOURCE:\n{url}")

            structured = extract_knowledge(
                op,
                enhanced_context
            )

            print("\n RAW LLM OUTPUT:\n")
            print(structured)

            if not structured or structured.strip() == "":

                print(" Empty LLM output")
                continue

            # REMOVE MARKDOWN JSON BLOCKS

            structured = re.sub(
                r"```json|```",
                "",
                structured
            ).strip()

            if not structured.startswith("{"):

                print(" Invalid JSON format")
                continue

            # =================================================
            # SAFE JSON PARSING
            # =================================================

            try:

                parsed = json.loads(structured)

                # =============================================
                # SAFE DEFAULT STRUCTURE
                # =============================================

                if "parameters" not in parsed:
                    parsed["parameters"] = {}

                if "tools" not in parsed:
                    parsed["tools"] = []

                if "gd_t" not in parsed:
                    parsed["gd_t"] = []

                if "tolerances" not in parsed:
                    parsed["tolerances"] = []

                # =============================================
                # ADD LOGICAL FALLBACKS
                # =============================================

                if len(parsed["parameters"]) == 0:

                    parsed["parameters"] = {

                        "Process Type": [
                            f"{op} machining operation"
                        ],

                        "Application": [
                            f"{op} is used in manufacturing industries"
                        ]

                    }

                if len(parsed["tools"]) == 0:

                    parsed["tools"] = [

                        "CNC Machine",
                        "Carbide Cutting Tool"

                    ]

                final_data.append(parsed)

                print(" Valid structured data added")

            except Exception as e:

                print(" JSON parsing failed:", e)

        except Exception as e:

            print(" Extraction failed:", e)

    # =====================================================
    # IF NO DATA FOUND AT ALL
    # =====================================================

    if len(final_data) == 0:

        print(" NO EXTRACTION FOUND - ADDING SAFE FALLBACK")

        final_data.append({

            "parameters": {

                "Process Type": [
                    f"{op} machining operation"
                ],

                "Application": [
                    f"{op} is commonly used in manufacturing industries"
                ],

                "Surface Finish": [
                    "Depends on machining conditions"
                ]

            },

            "tools": [

                "CNC Machine",
                "Carbide Tool"

            ],

            "gd_t": [

                "Flatness",
                "Parallelism"

            ],

            "tolerances": [

                "±0.05 mm"

            ]

        })

    # =====================================================
    # MERGING OUTPUTS
    # =====================================================

    merged = {

        "operation": op,
        "parameters": {},
        "tools": set(),
        "gd_t": set(),
        "tolerances": set()

    }

    for data in final_data:

        merge_parameters(

            merged["parameters"],
            data.get("parameters", {}),
            normalize_key

        )

        safe_update_set(
            merged["tools"],
            data.get("tools", [])
        )

        safe_update_set(
            merged["gd_t"],
            data.get("gd_t", [])
        )

        safe_update_set(
            merged["tolerances"],
            data.get("tolerances", [])
        )

    # =====================================================
    # CONVERT SETS TO LISTS
    # =====================================================

    merged["parameters"] = {

        k: list(v)

        for k, v in merged["parameters"].items()

    }

    merged["tools"] = list(merged["tools"])
    merged["gd_t"] = list(merged["gd_t"])
    merged["tolerances"] = list(merged["tolerances"])

    print("\n====================================")
    print(" FINAL MERGED OUTPUT")
    print("====================================\n")

    print(json.dumps(merged, indent=2))

    all_operations_data.append(merged)

    # =====================================================
    # SAVE JSON
    # =====================================================

    json_filename = os.path.join(

        OUTPUT_DIR,

        f"{op.replace(' ', '_').lower()}.json"

    )

    with open(

        json_filename,
        "w",
        encoding="utf-8"

    ) as jf:

        json.dump(

            merged,
            jf,
            indent=2,
            ensure_ascii=False

        )

    print(f"\n JSON SAVED: {json_filename}")

# =========================================================
# SAVE CSV FILES
# =========================================================

for data in all_operations_data:

    operation = data.get("operation", "")

    operation_rows = []

    # PARAMETERS

    for param, values in data.get("parameters", {}).items():

        for v in values:

            operation_rows.append({

                "operation": operation,
                "type": "parameter",
                "name": param,
                "sub_type": "",
                "value": v

            })

    # TOOLS

    for tool in data.get("tools", []):

        operation_rows.append({

            "operation": operation,
            "type": "tool",
            "name": tool,
            "sub_type": "",
            "value": tool

        })

    # GD&T

    for g in data.get("gd_t", []):

        operation_rows.append({

            "operation": operation,
            "type": "gd_t",
            "name": g,
            "sub_type": "",
            "value": g

        })

    # TOLERANCES

    for t in data.get("tolerances", []):

        operation_rows.append({

            "operation": operation,
            "type": "tolerance",
            "name": t,
            "sub_type": "",
            "value": t

        })

    # =====================================================
    # WRITE CSV
    # =====================================================

    csv_filename = os.path.join(

        OUTPUT_DIR,

        f"{operation.replace(' ', '_').lower()}.csv"

    )

    keys = [

        "operation",
        "type",
        "name",
        "sub_type",
        "value"

    ]

    with open(

        csv_filename,
        "w",
        newline="",
        encoding="utf-8"

    ) as cf:

        writer = csv.DictWriter(

            cf,
            fieldnames=keys,
            quoting=csv.QUOTE_ALL

        )

        writer.writeheader()
        writer.writerows(operation_rows)

    print(f"\n CSV SAVED: {csv_filename}")

print("\n FINAL CSV UPDATED SUCCESSFULLY\n")