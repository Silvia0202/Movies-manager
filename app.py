from flask import Flask, render_template, send_from_directory
from flask import request, redirect
from pymongo.errors import PyMongoError
from main import read_movies, create_movie, update_movie, delete_movie, filter_movies

app = Flask(__name__, template_folder=".")


@app.route("/")
def home():

    genre = request.args.get("genre", "")
    year = request.args.get("year", "")
    message = ""

    try:
        movies = filter_movies(genre, year)

    except ValueError:
        movies = []
        message = "Invalid year."

    except PyMongoError:
        movies = []
        message = "Database error."

    return render_template("index.html",
                           movies=movies,
                           message=message)

# CREATE
@app.route("/add", methods=["POST"])
def add():

    try:
        title = request.form["title"]
        year = request.form["year"]
        genre = request.form["genre"]
        rating = request.form["rating"]
        poster = request.form["poster"]
        plot = request.form["plot"]

        create_movie(title, year, genre, rating, poster, plot)

        message = "Movie added successfully!"

    except ValueError:
        message = "Invalid movie information."

    except PyMongoError:
        message = "Database error."

    return render_template("index.html",
                           movies=read_movies(),
                           message=message)

# UPDATE
@app.route("/update/<movie_id>", methods=["POST"])
def update(movie_id):

    try:
        rating = request.form["rating"]
        result = update_movie(movie_id, rating)

        if result.matched_count == 0:
            message = "Movie not found."

        elif result.modified_count == 0:
            message = "No changes made."

        else:
            message = "Movie updated successfully!"

    except ValueError:
        message = "Invalid rating."

    except PyMongoError:
        message = "Database error."

    return render_template("index.html",
                           movies=read_movies(),
                           message=message)


# DELETE
@app.route("/delete/<movie_id>", methods=["POST"])
def delete(movie_id):

    try:
        result = delete_movie(movie_id)

        if result.deleted_count == 1:
            message = "Movie deleted successfully!"
        else:
            message = "Movie not found."

    except PyMongoError:
        message = "Database error."

    return render_template("index.html",
                           movies=read_movies(),
                           message=message)

@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")

if __name__ == "__main__":
    app.run()