# MOVIES- Movies manager

## 1- project description

Movies is a application web that allows users to manage a collection of movies. The users can add, deleted, update and filter movies by genre and year

## Programming language and MongoDB driver used.
*Python
*PyMongo 
*Flask
*HTML and CSS
*Python-dotenv

## Database deployment: Atlas or local MongoDB.
This app uses MongoDB Atlas

## Database and collection Names
Database: movie_manager
collection: movies

## Dataset source
The data used in this app comes from the MongoDB sample dataset sample_mflix. I copied some movies from the original collection into my own collection to perfom CRUD operations. 

## Representative JSON document and an explanation of its structure

```
{
    "_id": {
        "$oid": "573a1390f29313caabcd446f"
    },
    "title": "A Corner in Wheat",
    "year": 1909,
    "genres": ["Short", "Drama"],
    "imdb": {
        "rating": 6.6
    },
    "plot": "A greedy tycoon decides, on a whim, to corner the world market in wheat. This doubles the price of bread, forcing the grain's producers into charity lines and further into poverty. The film..."
}
```


This exampple is an existing movie document from my MongoDB colelction. It includes the fields used by the app.

each movie is stored as a document in the db. the _id is an objectid that identify each movies. the tittle and plot are strings, year is a int, the genres is am array, the imbd fiels is an object that contains the movie rating is double, and the poster is an optional that has the image URL of the movie. 

## Installation and Setup

### dependencie and libraries
python -m pip install flask pymongo python-dotenv

### Configure MongoDB
Create a free cluster in MongoDB Atlas, load the data of sample_mflix, create a db user and allow your IP address and copy the connection string.

### Database connection
create a .env file and add the MONGODB connection text

load the data: pyhon setup.py 

### Run the app
start flask: python app.py
open: http://127.0.0.1:5000


## CRUD operation and filtering feature works.

### CREATE
the user can create a new movie, entering the movie information in the form and clicking the add movie button. insert_one() to save the new movie

### READ
The app retrive movies from the db and display them in card on the website using find()

### UPDATE
The user can update the rating of movie by clicking the edit button after entering a new rating. Update_one() and $set to updater the movie. 

### DELETE
The user can delet a movie clicking the delete button. delete_one() to delete the movie. 

### FILTERING
The user can filter movies by genre, year, or both. find() and $gt operator 
