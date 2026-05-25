from flask import Flask, render_template, request
import re

app = Flask(__name__)

MOVIES = [

# ================= ACTION =================

{"name":"Pathaan","genre":"Action","img":"https://image.tmdb.org/t/p/w500/rzRb63TldOKdKydCvWJM8B6EkPM.jpg"},
{"name":"War","genre":"Action","img":"https://image.tmdb.org/t/p/w500/8Y43POKjjKDGI9MH89NW0NAzzp8.jpg"},
{"name":"Jawan","genre":"Action","img":"https://image.tmdb.org/t/p/w500/jFt1gS4BGHlK8xt76Y81Alp4dbt.jpg"},
{"name":"Tiger Zinda Hai","genre":"Action","img":"https://image.tmdb.org/t/p/w500/6H6p82Q4x4M7ucm0P4w7sA2M9Kk.jpg"},
{"name":"John Wick","genre":"Action","img":"https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg"},
{"name":"Extraction 2","genre":"Action","img":"https://image.tmdb.org/t/p/w500/7gKI9hpEMcZUQpNgKrkDzJpbnNS.jpg"},
{"name":"Fast X","genre":"Action","img":"https://image.tmdb.org/t/p/w500/fiVW06jE7z9YnO4trhaMEdclSiC.jpg"},
{"name":"Mad Max Fury Road","genre":"Action","img":"https://image.tmdb.org/t/p/w500/hA2ple9q4qnwxp3hKVNhroipsir.jpg"},
{"name":"Nobody","genre":"Action","img":"https://image.tmdb.org/t/p/w500/oBgWY00bEFeZ9N25wWVyuQddbAo.jpg"},
{"name":"The Raid","genre":"Action","img":"https://image.tmdb.org/t/p/w500/1zmDAj5i5Z6g2bkOR4MKu0D1S8y.jpg"},
{"name":"Atomic Blonde","genre":"Action","img":"https://image.tmdb.org/t/p/w500/kKuwXUB3kxeecN9XK4jZjwAJ8gr.jpg"},


# ================= ADVENTURE =================

{"name":"Avatar The Way of Water","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg"},
{"name":"Interstellar","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"},
{"name":"Inception","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg"},
{"name":"Spider-Man No Way Home","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg"},
{"name":"Doctor Strange","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/uGBVj3bEbCoZbDjjl9wTxcygko1.jpg"},
{"name":"Harry Potter","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/c54HpQmuwXjHq2C9wmoACjxoom3.jpg"},
{"name":"Jungle Cruise","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/9dKCd55IuTT5QRs989m9Qlb7d2B.jpg"},
{"name":"Uncharted","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/rJHC1RUORuUhtfNb4Npclx0xnOf.jpg"},
{"name":"The Lost City","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/neMZH82Stu91d3iqvLdNQfqPPyl.jpg"},
{"name":"Dune","genre":"Adventure","img":"https://image.tmdb.org/t/p/w500/d5NXSklXo0qyIYkgV94XAgMIckC.jpg"},


# ================= ANIMATION =================

{"name":"Frozen","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/kgwjIb2JDHRhNk13lmSxiClFjVk.jpg"},
{"name":"Encanto","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/4j0PNHkMr5ax3IA8tjtxcmPU3QT.jpg"},
{"name":"Soul","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/hm58Jw4Lw8OIeECIq5qyPYhAeRJ.jpg"},
{"name":"Luca","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/jTswp6KyDYKtvC52GbHagrZbGvD.jpg"},
{"name":"Turning Red","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/qsdjk9oAKSQMWs0Vt5Pyfh6O4GZ.jpg"},
{"name":"Coco","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/eKi8dIrr8voobbaGzDpe8w0PVbC.jpg"},
{"name":"Toy Story","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg"},
{"name":"Kung Fu Panda","genre":"Animation","img":"https://image.tmdb.org/t/p/w500/wWt4JYXTg5Wr3xBW2phBrMKgp3x.jpg"},

# ================= BIOGRAPHY =================


{"name":"Oppenheimer","genre":"Biography","img":"https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg"},
{"name":"Rocketry The Nambi Effect","genre":"Biography","img":"https://image.tmdb.org/t/p/w500/cM2goK8GtaM2.jpg"},
{"name":"Ford v Ferrari","genre":"Biography","img":"https://image.tmdb.org/t/p/w500/dR1Ju50iudrOh3YgfwkAU1g2HZe.jpg"},
{"name":"Bohemian Rhapsody","genre":"Biography","img":"https://image.tmdb.org/t/p/w500/lHu1wtNaczFPGFDTrjCSzeLPTKN.jpg"},
{"name":"The Social Network","genre":"Biography","img":"https://image.tmdb.org/t/p/w500/n0ybibhJtQ5icDqTp8eRytcIHJx.jpg"},
# ================= COMEDY =================

{"name":"3 Idiots","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/66A9MqXOyVFCssoloscw79z8Tew.jpg"},
{"name":"Jumanji Welcome to the Jungle","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/pSgXKPU5h6U89ipF7HBYajvYt7j.jpg"},
{"name":"Central Intelligence","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/qmxhjmpT0O6mYfr0XeBOp1D6jFV.jpg"},
{"name":"The Hangover","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg"},
{"name":"Free Guy","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/xmbU4JTUm8rsdtn7Y3Fcm30GpeT.jpg"},
{"name":"Deadpool","genre":"Comedy","img":"https://image.tmdb.org/t/p/w500/fSRb7vyIP8rQpL0I47P3qUsEKX3.jpg"},

# ================= CRIME =================

{"name":"Nightcrawler","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/gYPIRu0jX2j8O9tY4F4iK5xj.jpg"},
{"name":"Prisoners","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/uhviyknTT5cEQXbn6vWIqfM4vGm.jpg"},
{"name":"The Departed","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/nT97ifVT2J1yMQmeq20Qblg61T.jpg"},
{"name":"Heat","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/umSVjVdbVwtx5ryCA2QXL44Durm.jpg"},
{"name":"Joker","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg"},
{"name":"The Godfather","genre":"Crime","img":"https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg"},

# ================= FANTASY =================

{"name":"Thor Ragnarok","genre":"Fantasy","img":"https://image.tmdb.org/t/p/w500/rzRwTcFvttcN1ZpX2xv4j3tSdJu.jpg"},
{"name":"Shazam","genre":"Fantasy","img":"https://image.tmdb.org/t/p/w500/xnopI5Xtky18MPhK40cZAGAOVeV.jpg"},
{"name":"Avatar","genre":"Fantasy","img":"https://image.tmdb.org/t/p/w500/kyeqWdyUXW608qlYkRqosgbbJyK.jpg"},

# ================= HISTORICAL =================

{"name":"Kesari","genre":"Historical","img":"https://image.tmdb.org/t/p/w500/w12.jpg"},
{"name":"Padmaavat","genre":"Historical","img":"https://image.tmdb.org/t/p/w500/6Ar84Mv7xJ1r1tFoZT3zh0TBTtR.jpg"},
{"name":"Tanhaji","genre":"Historical","img":"https://image.tmdb.org/t/p/w500/3NQ0Jb8abX0xQ2dbZlZTa3YL6hF.jpg"},
{"name":"Gladiator","genre":"Historical","img":"https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg"},

# ================= HORROR =================

{"name":"The Conjuring","genre":"Horror","img":"https://image.tmdb.org/t/p/w500/wVYREutTvI2tmxr6ujrHT704wGF.jpg"},
{"name":"The Nun","genre":"Horror","img":"https://image.tmdb.org/t/p/w500/sFC1ElvoKGdHJIWRpNB3xWJ9lJA.jpg"},
{"name":"IT","genre":"Horror","img":"https://image.tmdb.org/t/p/w500/9E2y5Q7WlCVNEhP5GiVTjhEhx1o.jpg"},
{"name":"Annabelle","genre":"Horror","img":"https://image.tmdb.org/t/p/w500/yQ4p6XymBzW6r8YqZl0j4z6m8.jpg"},

# ================= ROMANTIC =================

{"name":"Titanic","genre":"Romantic","img":"https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"},
{"name":"Kabir Singh","genre":"Romantic","img":"https://image.tmdb.org/t/p/w500/ziEuG1essDuWuC5lpWUaw1uXY2O.jpg"},
{"name":"Kal Ho Naa Ho","genre":"Romantic","img":"https://image.tmdb.org/t/p/w500/prN5.jpg"},

# ================= ROM-COM =================

{"name":"Yeh Jawaani Hai Deewani","genre":"Rom-Com","img":"https://image.tmdb.org/t/p/w500/em39H81XLCDgXsI7E5kyAjmwruQ.jpg"},
{"name":"Zindagi Na Milegi Dobara","genre":"Rom-Com","img":"https://image.tmdb.org/t/p/w500/z0wzGkP7L8s8AjtKoa6HgMHqmpY.jpg"},
{"name":"Crazy Rich Asians","genre":"Rom-Com","img":"https://image.tmdb.org/t/p/w500/1XxL4LJ5WHdrcYcihEZUCgNCpAW.jpg"},

# ================= SUPERHERO =================

{"name":"Avengers Endgame","genre":"Superhero","img":"https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg"},
{"name":"Iron Man","genre":"Superhero","img":"https://image.tmdb.org/t/p/w500/78lPtwv72eTNqFW9COBYI0dWDJa.jpg"},
{"name":"The Batman","genre":"Superhero","img":"https://image.tmdb.org/t/p/w500/74xTEgt7R36Fpooo50r9T25onhq.jpg"},

# ================= ZOMBIE =================

{"name":"World War Z","genre":"Zombie","img":"https://image.tmdb.org/t/p/w500/Ha5t0J21eyiq6Az1EXzx0iwsGH.jpg"},
{"name":"Train to Busan","genre":"Zombie","img":"https://image.tmdb.org/t/p/w500/3H1WFCuxyNRP35oiL2qqwhAXxc0.jpg"},

# ================= ACTION COMEDY =================

{"name":"Free Guy","genre":"Action Comedy","img":"https://image.tmdb.org/t/p/w500/xmbU4JTUm8rsdtn7Y3Fcm30GpeT.jpg"},
{"name":"Red Notice","genre":"Action Comedy","img":"https://image.tmdb.org/t/p/w500/lAXONuqg41NwUMuzMiFvicDET9Y.jpg"},

# ================= ACTION THRILLER =================

{"name":"Mission Impossible Dead Reckoning","genre":"Action Thriller","img":"https://image.tmdb.org/t/p/w500/NNxYkU70HPurnNCSiCjYAmacwm.jpg"},
{"name":"The Gray Man","genre":"Action Thriller","img":"https://image.tmdb.org/t/p/w500/8cXbitsS6dWQ5gfMTZdorpAAzEH.jpg"},

]

GENRES = sorted(list(set(movie["genre"] for movie in MOVIES)))

def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9]', '', text).lower()

@app.route("/")
def home():

    search = request.args.get("search", "")
    genre = request.args.get("genre", "")

    filtered_movies = []
    recommendations = []

    if search:

        clean_search = clean_text(search)

        filtered_movies = [
            movie for movie in MOVIES
            if clean_search in clean_text(movie["name"])
        ]

        if filtered_movies:
            movie_genre = filtered_movies[0]["genre"]

            recommendations = [
                movie for movie in MOVIES
                if movie["genre"] == movie_genre
                and movie["name"] != filtered_movies[0]["name"]
            ][:8]

    elif genre:

        filtered_movies = [
            movie for movie in MOVIES
            if movie["genre"].lower() == genre.lower()
        ]

        recommendations = filtered_movies[:8]

    recent_movies = MOVIES[:12]

    return render_template(
        "index.html",
        movies=filtered_movies,
        recommendations=recommendations,
        genres=GENRES,
        recent_movies=recent_movies,
        selected_genre=genre,
        search=search
    )

if __name__ == "__main__":
    app.run(debug=True)