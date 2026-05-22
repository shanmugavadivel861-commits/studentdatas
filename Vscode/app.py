from flask import Flask, render_template, request, redirect, url_for, jsonify   
import sqlite3
import os
from flask import session

app = Flask(__name__)
app.secret_key = "your_super_secret_key_here"

#if os.path.exists("students.db"):  # delete database
 #   os.remove("students.db")

def init_db():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS students (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        register TEXT NOT NULL,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL,
                        phone TEXT NOT NULL,
                        gender TEXT NOT NULL,
                        course TEXT NOT NULL,
                        dob TEXT NOT NULL,
                        address TEXT NOT NULL)''')
    conn.commit()
    conn.close()

init_db()


@app.route('/dashboard')          
def dashboard():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    conn.close()

    role=session.get('role', 'user')
    return render_template('dashboard.html', students=students, role=role)  

@app.route('/logout', methods=['POST'])
def logout():
    session.clear()  # clear session data
    return redirect(url_for('home'))  
    

@app.route('/')
def home():
    return render_template("login.html")


@app.route('/login', methods=['POST'])   
def login():
    username = request.form['username']
    password = request.form['password']

    if username == "admin" and password == "admin@123":
        session['role']='admin'
        return redirect(url_for('dashboard'))
    elif username == "user" and password == "user@123":
        session['role']='user'
        return redirect(url_for('dashboard'))
    else:
        return "Invalid credentials"


@app.route('/add')
def addpage():
    return render_template("addinfo.html")


@app.route('/addinfo', methods=['POST'])
def addinfo():
    registernumber = request.form['register']
    username = request.form['name']
    email = request.form['email']
    phonenumber = request.form['phone']
    gender = request.form['gender']
    course = request.form['course']
    Dateofbirth = request.form['dob']
    address = request.form['address']

    conn = sqlite3.connect('students.db')           
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO students(register,name,email,phone,gender,course,dob,address) VALUES (?,?,?,?,?,?,?,?)""",
        (registernumber, username, email, phonenumber, gender, course, Dateofbirth, address))                                                # ✅ Fix 3: 8 columns = 8 ?
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))  

@app.route('/update')
def updatepage():
    return render_template("update.html")

@app.route('/update' ,methods=['POST'])
def update():
    student_id = request.form['id']
    new_name = request.form['name']
    new_gender = request.form['gender']
    new_address = request.form['address']


    conn=sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name = ? , address = ? , gender = ? WHERE id = ? ",
                   (new_name,new_address,new_gender,student_id))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

@app.route('/delete')
def deletepage():
    return render_template("delete.html")

@app.route('/delete', methods=['POST'])
def delete():
    studen_id = request.form['id']

    conn = sqlite3.connect('students.db')
    cursor =conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ? ",(studen_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard')) 





if __name__ == '__main__':
    app.run(debug=True)
