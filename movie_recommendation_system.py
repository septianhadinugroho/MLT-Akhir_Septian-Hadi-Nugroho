# =========================================================
# Proyek Akhir Machine Learning Terapan – Dicoding
# Sistem Rekomendasi Film
# =========================================================

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error
import warnings
warnings.filterwarnings("ignore")


def main():
    print("=" * 70)
    print("SISTEM REKOMENDASI FILM - MOVIELENS")
    print("=" * 70)

    # =====================================================
    # 1. DATA LOADING
    # =====================================================
    movies = pd.read_csv("dataset/movies.csv")
    ratings = pd.read_csv("dataset/ratings.csv")

    print("Dataset berhasil dimuat")
    print(f"Jumlah film   : {len(movies)}")
    print(f"Jumlah rating : {len(ratings)}")
    print(f"Jumlah user   : {ratings['userId'].nunique()}")

    # =====================================================
    # 2. DATA PREPARATION
    # =====================================================
    movie_rating_counts = ratings.groupby("movieId").size()
    popular_movies = movie_rating_counts[movie_rating_counts >= 10].index

    movies = movies[movies["movieId"].isin(popular_movies)].reset_index(drop=True)
    ratings = ratings[ratings["movieId"].isin(popular_movies)].reset_index(drop=True)

    print("\nData setelah filtering")
    print(f"Jumlah film   : {len(movies)}")
    print(f"Jumlah rating : {len(ratings)}")

    # =====================================================
    # 3. CONTENT-BASED FILTERING
    # =====================================================
    movies["content"] = movies["genres"].str.replace("|", " ", regex=False)

    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(movies["content"])

    cosine_sim_movies = cosine_similarity(tfidf_matrix)
    indices = pd.Series(movies.index, index=movies["title"]).drop_duplicates()

    def recommend_content_based(title, top_n=5):
        idx = indices[title]
        sim_scores = list(enumerate(cosine_sim_movies[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n + 1]
        movie_indices = [i[0] for i in sim_scores]
        return movies.iloc[movie_indices][["title", "genres"]]

    def precision_at_k(title, k=5):
        input_genres = set(
            movies[movies["title"] == title]["genres"].values[0].split("|")
        )
        recs = recommend_content_based(title, k)
        relevant = sum(
            1 for g in recs["genres"]
            if input_genres.intersection(set(g.split("|")))
        )
        return relevant / k

    precision_cb = precision_at_k("Toy Story (1995)", 5)

    # =====================================================
    # 4. COLLABORATIVE FILTERING (USER-BASED)
    # =====================================================
    top_users = (
        ratings.groupby("userId")
        .size()
        .sort_values(ascending=False)
        .head(500)
        .index
    )
    ratings_sampled = ratings[ratings["userId"].isin(top_users)]

    train_data, test_data = train_test_split(
        ratings_sampled, test_size=0.2, random_state=42
    )

    user_movie_matrix = train_data.pivot_table(
        index="userId", columns="movieId", values="rating"
    ).fillna(0)

    user_similarity = cosine_similarity(user_movie_matrix)
    user_similarity_df = pd.DataFrame(
        user_similarity,
        index=user_movie_matrix.index,
        columns=user_movie_matrix.index,
    )

    movie_means = train_data.groupby("movieId")["rating"].mean()
    global_mean = train_data["rating"].mean()

    def predict_rating(user_id, movie_id):
        if movie_id not in user_movie_matrix.columns:
            return movie_means.get(movie_id, global_mean)
        if user_id not in user_movie_matrix.index:
            return global_mean

        sim_scores = user_similarity_df[user_id]
        ratings_vec = user_movie_matrix[movie_id]
        mask = ratings_vec > 0

        if mask.sum() == 0:
            return movie_means.get(movie_id, global_mean)

        return np.dot(sim_scores[mask], ratings_vec[mask]) / np.sum(
            np.abs(sim_scores[mask])
        )

    def recommend_collaborative(user_id, top_n=5):
        user_ratings = user_movie_matrix.loc[user_id]
        unseen_movies = user_ratings[user_ratings == 0].index

        predictions = []
        for movie_id in unseen_movies:
            predictions.append((movie_id, predict_rating(user_id, movie_id)))

        predictions = sorted(predictions, key=lambda x: x[1], reverse=True)[:top_n]
        result = movies[movies["movieId"].isin([p[0] for p in predictions])]
        return result[["title", "genres"]]

    # =====================================================
    # 5. EVALUATION
    # =====================================================
    y_true, y_pred = [], []

    for _, row in test_data.iterrows():
        y_true.append(row["rating"])
        y_pred.append(predict_rating(row["userId"], row["movieId"]))

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)

    # =====================================================
    # 6. OUTPUT
    # =====================================================
    print("\nHASIL EVALUASI")
    print(f"Precision@5 Content-Based Filtering : {precision_cb:.4f}")
    print(f"RMSE Collaborative Filtering        : {rmse:.4f}")
    print(f"MAE  Collaborative Filtering        : {mae:.4f}")

    print("\nContoh Top-5 Rekomendasi Collaborative Filtering:")
    print(recommend_collaborative(user_movie_matrix.index[0], 5))


if __name__ == "__main__":
    main()