import re

salaries = ["$1000", "1200", "1,500", "$2,000"]

# Traditional method
traditional_cleaned = [int(s.replace("$", "").replace(",", "")) for s in salaries]

# AI/Regex method (simulated smart cleaning)
ai_cleaned = [int(re.sub(r"[^\d]", "", s)) for s in salaries]

print("Traditional Cleaned Salaries:", traditional_cleaned)
print("AI Cleaned Salaries:", ai_cleaned)
