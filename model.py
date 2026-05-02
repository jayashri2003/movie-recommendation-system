# import pandas as pd

# ratings = pd.read_csv("data/ratings.csv")
# movies = pd.read_csv("data/movies.csv")

# print(ratings.head())
# print(movies.head())

# import pandas as pd

# # Load data
# ratings = pd.read_csv("data/ratings.csv")

# # Create user-item matrix
# matrix = ratings.pivot_table(index='userId', columns='movieId', values='rating')

# # Show matrix
# print(matrix.head())

# import pandas as pd
# from sklearn.metrics.pairwise import cosine_similarity

# # Load data
# ratings = pd.read_csv("data/ratings.csv")

# # Create matrix
# matrix = ratings.pivot_table(index='userId', columns='movieId', values='rating')

# # Fill missing values with 0
# matrix_filled = matrix.fillna(0)

# # Compute similarity
# similarity = cosine_similarity(matrix_filled)

# # Convert to DataFrame for readability
# similarity_df = pd.DataFrame(similarity, index=matrix.index, columns=matrix.index)

# # Show similarity
# print(similarity_df.head())

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load data
ratings = pd.read_csv("data/ratings.csv")
movies = pd.read_csv("data/movies.csv")

# Create matrix
matrix = ratings.pivot_table(index='userId', columns='movieId', values='rating')

# Fill missing values
matrix_filled = matrix.fillna(0)

# Similarity
similarity = cosine_similarity(matrix_filled)
similarity_df = pd.DataFrame(similarity, index=matrix.index, columns=matrix.index)

def recommend(user_id, top_n=5):
    if user_id not in matrix.index:
        return ["User not found"]

    similar_users = similarity_df[user_id].sort_values(ascending=False)[1:11]

    recommendations = {}

    for sim_user in similar_users.index:
        similarity_score = similarity_df[user_id][sim_user]
        user_ratings = matrix.loc[sim_user]

        for movie_id, rating in user_ratings.items():
            if pd.isna(matrix.loc[user_id][movie_id]) and not pd.isna(rating):
                recommendations[movie_id] = recommendations.get(movie_id, 0) + rating * similarity_score

    if not recommendations:
        return ["No recommendations found"]

    recommended_movies = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:top_n]

    return [movies[movies['movieId'] == m[0]]['title'].values[0] for m in recommended_movies]

# 👉 TEST (important)
print("Recommendations for User 1:")
print(recommend(1))