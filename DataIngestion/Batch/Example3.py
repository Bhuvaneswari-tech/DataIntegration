#Example 3: Batch – Word Count in Text
text = "apple orange apple banana apple"
words = text.split()

# Count all at once
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

print("Batch word count:", counts)
