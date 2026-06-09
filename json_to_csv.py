import json
import csv
import os

# ==========================================
# LOAD JSON
# ==========================================

with open("outputs/contour_milling.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# ==========================================
# CSV FILE
# ==========================================

csv_file = "final_merged_output.csv"

file_exists = os.path.isfile(csv_file)

# ==========================================
# WRITE CSV
# ==========================================

with open(csv_file, "a", newline="", encoding="utf-8") as csvfile:

    writer = csv.writer(csvfile)

    # HEADER
    if not file_exists:

        writer.writerow([
            "operation",
            "type",
            "name",
            "sub_type",
            "value"
        ])

    operation = data.get("operation", "")

    # ==========================================
    # PARAMETERS
    # ==========================================

    parameters = data.get("parameters", {})

    for param_name, values in parameters.items():

        for val in values:

            writer.writerow([
                operation,
                "parameter",
                param_name,
                "",
                str(val)
            ])

    # ==========================================
    # TOOLS
    # ==========================================

    tools = data.get("tools", [])

    for tool in tools:

        writer.writerow([
            operation,
            "tool",
            tool,
            "",
            ""
        ])

    # ==========================================
    # TOLERANCES
    # ==========================================

    tolerances = data.get("tolerances", [])

    for tol in tolerances:

        writer.writerow([
            operation,
            "tolerance",
            "",
            "",
            tol
        ])

print("FINAL CSV UPDATED SUCCESSFULLY")