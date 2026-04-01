from flask import Flask, render_template, request

app = Flask(__name__)

movies = [
    {"name": "RRR", "time": "10:00 AM", "seats": 20},
    {"name": "Pushpa", "time": "1:00 PM", "seats": 15},
    {"name": "Pathaan", "time": "6:00 PM", "seats": 25}
]

TICKET_PRICE = 150


@app.route('/')
def home():
    return render_template("index.html", movies=movies)


@app.route('/book', methods=['POST'])
def book():
    movie_index = int(request.form['movie'])
    tickets = int(request.form['tickets'])

    movie = movies[movie_index]

    if tickets <= 0:
        return "<h2>Invalid ticket number</h2><a href='/'>Go Back</a>"

    if tickets > movie["seats"]:
        return "<h2>Not enough seats available!</h2><a href='/'>Go Back</a>"

    total = tickets * TICKET_PRICE
    movie["seats"] -= tickets

    return render_template(
        "success.html",
        movie=movie["name"],
        tickets=tickets,
        total=total,
        payment="SUCCESS"
    )


if __name__ == "__main__":
    print("Starting Flask App...")   # (for testing)
    app.run(debug=True)
