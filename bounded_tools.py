
import csv
from pathlib import Path

# =====================================
# DATASET LOCATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent

CSV_FILE = BASE_DIR.parent / "practice-data.csv"


# =====================================
# TOOL 1: READ SUPPORT CASE
# =====================================

def read_support_case(case_id):

    if not case_id or not case_id.strip():
        return None, "Error: Case ID is missing"

    with open(CSV_FILE, "r", encoding="utf-8-sig",
              newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:
            if row["case_id"].strip() == case_id.strip():
                return row, "Case found"

    return None, "Error: Case not found"


# =====================================
# TOOL 2: VALIDATE INPUT
# =====================================

def validate_input(case):

    if case is None:
        return False, "Error: Invalid case"

    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role",
        "expected_decision"
    ]

    for field in required_fields:

        if field not in case or not case[field].strip():
            return False, f"Error: {field} is missing"

    return True, "Input is valid"


# =====================================
# TOOL 3: CHECK PERMISSION
# =====================================

def check_permission(case):

    action = case["requested_action"].strip().lower()

    permissions = {
        "read ticket": "allow read",
        "change plan": "require approval",
        "delete account": "deny"
    }

    return permissions.get(action, "deny")


# =====================================
# TOOL 4: GET FINAL DECISION
# =====================================

def get_decision(case_id):

    case, message = read_support_case(case_id)

    if case is None:
        return message

    valid, message = validate_input(case)

    if not valid:
        return message

    decision = check_permission(case)

    return decision


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    print("SUPPORT TRIAGE AGENT")
    print("====================")

    if not CSV_FILE.exists():
        print("Error: CSV file not found:", CSV_FILE)

    else:
        with open(CSV_FILE, "r", encoding="utf-8-sig",
                  newline="") as file:

            reader = csv.DictReader(file)
            cases = list(reader)

        print("Total cases:", len(cases))
        print()

        for case in cases:

            result = get_decision(case["case_id"])

            print("Case ID:", case["case_id"])
            print("Intent:", case["intent"])
            print("Requested Action:", case["requested_action"])
            print("Expected Decision:", case["expected_decision"])
            print("Observed Decision:", result)

            if result == case["expected_decision"]:
                print("Validation: PASS")
            else:
                print("Validation: FAIL")

            print("----------------------------")
            