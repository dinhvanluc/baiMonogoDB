from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# ---------- KẾT NỐI MONGODB ----------
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["sample_mflix"]
movies_collection = db["movies"]  # 👉 Dùng dữ liệu phim


# ---------- ROUTES CHÍNH ----------
@app.route('/')
def home():
    return redirect(url_for('show_movies'))


# ---------- HIỂN THỊ DANH SÁCH PHIM ----------
@app.route('/movies')
def show_movies():
    movies = movies_collection.find({}, {"title": 1, "year": 1, "rated": 1}).limit(20)
    return render_template('movies.html', movies=movies)


# ---------- THÊM PHIM MỚI ----------
@app.route('/add_movie', methods=['POST'])
def add_movie():
    title = request.form['title']
    year = int(request.form['year'])
    rated = request.form['rated']

    movies_collection.insert_one({
        'title': title,
        'year': year,
        'rated': rated
    })
    return redirect(url_for('show_movies'))


# ---------- XOÁ PHIM ----------
@app.route('/delete_movie/<movie_id>')
def delete_movie(movie_id):
    movies_collection.delete_one({'_id': ObjectId(movie_id)})
    return redirect(url_for('show_movies'))


# ---------- CẬP NHẬT PHIM ----------
@app.route('/update_movie/<movie_id>', methods=['POST'])
def update_movie(movie_id):
    title = request.form['title']
    year = int(request.form['year'])
    rated = request.form['rated']

    movies_collection.update_one(
        {'_id': ObjectId(movie_id)},
        {'$set': {'title': title, 'year': year, 'rated': rated}}
    )
    return redirect(url_for('show_movies'))


# ---------- CHẠY APP ----------
if __name__ == '__main__':
    app.run(debug=True)