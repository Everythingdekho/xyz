from flask import Flask, render_template, request
import sqlite3

apy = Flask(__name__)

@apy.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE  IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        password INTEGER NOT NULL
        )''')
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()
        conn.close()

        return f"Data save ho gaya {username} ka!"
    return render_template('login.html')

        

if __name__ == '__main__':
    apy.run(debug=True)
 