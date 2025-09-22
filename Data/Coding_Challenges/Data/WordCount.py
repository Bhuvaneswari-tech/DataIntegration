from collections import Counter

reviews = [
    "The movie was good and amazing",
    "The service was poor and bad",
    "Amazing experience but food was bad",
    "Really good staff and good environment"
]

keywords = ["good", "amazing", "bad", "poor"]

# Count occurrences
word_counts = Counter()
for review in reviews:
    for word in review.lower().split():
        if word in keywords:
            word_counts[word] += 1

print("Sentiment Word Counts:", dict(word_counts))
