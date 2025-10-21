from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# Kết nối MongoDB Atlas
client = MongoClient("mongodb://localhost:27017/")
db = client["demo"]
collection = db["product"]



#  Trang chủ - hiển thị danh sách phim

@app.route('/')
def index():
    movies = collection.find().limit(20)
    return render_template('index.html', movies=movies)

@app.route('/add', methods=['GET', 'POST'])
def add_movie():
    if request.method == 'POST':
        title = request.form['title']
        director = request.form['director']
        year = int(request.form['year'])
        collection.insert_one({"title": title, "director": director, "year": year})
        return redirect(url_for('index'))
    return render_template('add.html')


@app.route('/edit/<id>', methods=['GET', 'POST'])
def edit_movie(id):
    movie = collection.find_one({'_id': ObjectId(id)})
    if request.method == 'POST':
        title = request.form['title']
        director = request.form['director']
        year = int(request.form['year'])
        collection.update_one({'_id': ObjectId(id)}, {'$set': {'title': title, 'director': director, 'year': year}})
        return redirect(url_for('index'))
    return render_template('edit.html', movie=movie)


@app.route('/delete/<id>')
def delete_movie(id):
    collection.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))


@app.route('/stats')
def stats():
    pipeline = [
        {"$match": {"director": {"$ne": None}}},
        {"$group": {"_id": "$director", "total_movies": {"$sum": 1}}},
        {"$sort": {"total_movies": -1}},
        {"$limit": 5}
    ]
    stats_data = list(collection.aggregate(pipeline))
    return render_template('stats.html', stats=stats_data)

if __name__ == '__main__':
    app.run(debug=True)
