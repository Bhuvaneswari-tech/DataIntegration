import pandas as pd
import numpy as np

#Challenge 1: Movie Ratings Analysis

# Movie ratings with some missing values
data = {
    "Movie": ["Inception", "Inception", "Titanic", "Titanic", "Avatar", "Avatar"],
    "Rating": [5, np.nan, 4, np.nan, 3, 5]
}

df = pd.DataFrame(data)
print("Original Data:\n", df)

# Fill missing values with the average rating of that movie
df['Rating'] = df.groupby('Movie')['Rating'].transform(lambda x: x.fillna(x.mean()))

#print(df['Rating'])

# Find average rating per movie
avg_ratings = df.groupby("Movie")["Rating"].mean().reset_index()
print("\nMovie-wise Average Ratings:\n", avg_ratings)
