# gradesreport.py

def calculate_gpa(results):
    """
    results: የተማሪ ውጤቶች ዝርዝር፣ ምሳሌ [{"course":"Math","grade":3.5}, {"course":"Physics","grade":4.0}]
    """
    if not results:
        return 0.0
    total = sum(r["grade"] for r in results)
    return total / len(results)
