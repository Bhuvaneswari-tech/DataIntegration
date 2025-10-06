# Simple user rating data
#Movie Recommendation (Simple Collaborative Filtering Example)
user_ratings = {"Alice": [4, 5, 3, 2],
                "Bob": [5, 4, 4, 3]}

# Simple logic: recommend a movie with highest average rating from other users
movies = ["Inception", "Avengers", "Titanic", "Joker"]
average_ratings = [sum([ratings[i] for ratings in user_ratings.values()])/len(user_ratings)
                   for i in range(len(movies))]

# Recommend the movie with highest rating
recommended_movie = movies[average_ratings.index(max(average_ratings))]
print("Recommended Movie:", recommended_movie)
