#Example 4: Real-Time – Word Count
import time

words = ["apple", "orange", "apple", "banana", "apple"]
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1
    print("Updated counts:", counts)
    time.sleep(1)
