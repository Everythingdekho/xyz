# from flask import Flask , render_template , request
# import sqlite3
# conn = sqlite.connect('data.db')
# cursor = conn.cursor()
# # apk = Flask(__name__)

# @apk.route('/' , methods=['GET','POST'])
# def form():
#     if request.method == "POST":
#         Name = request.form['Name']
#         Mobile = request.form['Mobile']
#         Password = request.form['Password']
#         return f"Welcome {Name} your mobile number is {Mobile}your Password is {Password} !"
#     return render_template('form.html')

# if __name__ == '__main__':
#     apk.run(debug=True)

import sqlite3
print(sqlite3.sqlite_version)