#Khaile Vallejo
#7.2 Assignment

from dotenv import dotenv_values
import mysql.connector

# connecting to database
config = dotenv_values(".env")

db = mysql.connector.connect(
    host=config["HOST"],
    user=config["USER"],
    password=config["PASSWORD"],
    database=config["DATABASE"]
)

cursor = db.cursor()

def show_films(cursor, title):

    cursor.execute(
        "select film_name as Name, "
        "film_director as Director, "
        "genre_name as Genre, "
        "studio_name as 'Studio Name' "
        "from film "
        "INNER JOIN genre ON film.genre_id=genre.genre_id "
        "INNER JOIN studio ON film.studio_id=studio.studio_id"
    )

    films = cursor.fetchall()

    print("\n -- {} --".format(title))

    for film in films:
        print(
            "Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n"
            .format(film[0], film[1], film[2], film[3])
        )

show_films(cursor, "DISPLAYING FILMS")

        #Insert X-MEN: First Class
cursor.execute("""
            INSERT INTO film
            (film_name, film_releaseDate, film_runtime,
            film_director, studio_id, genre_id)
            VALUES
            ('X-Men: First Class', 2011, 132,
            'Matthew Vaughn', 1, 2)
        """)

db.commit()

show_films(cursor, "DISPLAYING FILMS AFTER INSERT")

        #Update Alien to horror
cursor.execute("""
            UPDATE film
            SET genre_id = 1
            WHERE film_name = 'Alien'
        """)

db.commit()

show_films(cursor, "DISPLAYING FILMS AFTER UPDATE")

        #Delete Gladiator
cursor.execute("""
           DELETE FROM film
           WHERE film_name = 'Gladiator'
       """)

db.commit()

show_films(cursor,"DISPLAYING FILMS AFTER DELETE")

db.close()