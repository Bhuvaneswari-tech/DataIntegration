#Example 2: Real-Time – Processing Numbers as They Arrive
import time

# Real-time: process numbers as they come
stream = [10, 20, 30, 40, 50]

for num in stream:
    print("Processing in real-time:", num)
    time.sleep(1)   # simulate delay
