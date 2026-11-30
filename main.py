from pymongo import MongoClient
from dotenv import load_dotenv
import os
from bson import ObjectId

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

db = client["movie_manager"]
movies = db["movies"]


# READ
def read_movies():
    return list(movies.find())


# CREATE
def create_movie(title, year, genre, rating, poster, plot):

    if not title.strip() or not genre.strip():
        raise ValueError("Title and genre are required.")

    year = int(year)
    rating = float(rating)

    if year < 1888 or year > 2100:
        raise ValueError("Invalid release year.")

    if not 0 <= rating <= 10:
        raise ValueError("Rating must be between 0 and 10.")

    movie = {
        "title": title,
        "year": year,
        "genres": [genre],
        "imdb": {"rating": rating},
        "poster": poster,
        "plot": plot
    }

    return movies.insert_one(movie)

# UPDATE
def update_movie(movie_id, rating):

    rating = float(rating)

    if not 0 <= rating <= 10:
        raise ValueError("Invalid rating.")

    result = movies.update_one(
        {"_id": ObjectId(movie_id)},
        {"$set": {"imdb.rating": rating}}
    )

    return result

# DELETE
def delete_movie(movie_id):

    result = movies.delete_one(
        {"_id": ObjectId(movie_id)}
    )

    return result

# FILTER
def filter_movies(genre, year):

    query = {}

    if genre:
        query["genres"] = genre.strip()

    if year:
        year = int(year)

        if year < 1888 or year > 2100:
            raise ValueError("Invalid year.")

        query["year"] = {"$gt": year}

    return list(movies.find(query))
