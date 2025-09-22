from difflib import SequenceMatcher

system1 = ["Jonathan", "Alice", "Robert"]
system2 = ["John", "Alicia", "Rob"]

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio() * 100

print("Duplicate Matching (AI Similarity > 70%):")
for s1 in system1:
    for s2 in system2:
        sim = similarity(s1, s2)
        if sim > 70:
            print(f"{s1} ↔ {s2} (Similarity: {sim:.2f}%)")
