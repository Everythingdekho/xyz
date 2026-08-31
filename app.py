# # from flask import Flask , render_template
# # app = Flask(__name__)
# # @app.route('/')
# # def home():
# #     return "hello world"
# # @app.route('/about')
# # def about():
# #     return "about page hai ye bhen k mama"

# # @app.route("/abc")
# # def abc():
# #     return "abc"

# # @app.route("/user/<username>")
# # def profile(username):
# #     return f"ye profile page hai {username} ka"

# # @app.route("/blog")
# # def blog():
# #     name = "rahul"
# #     return render_template('index.html' , name = name)


# # if __name__ == __name__:
# #     app.run(debug=True)

# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         return f"Welcome {username}! Tera password hai: {password}"
#     return render_template('login.html')

# if __name__ == '__main__':
#     app.run(debug=True)

import sqlite3
connection = sqlite3.connect('database.db')
cursor = connection.cursor()
cursor.execute('''SELECT*FROM users''')
users = cursor.fetchall()
print(users)
