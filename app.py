from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# ======================
# KONEKSI KE MAMP MYSQL
# ======================
db = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="lkscrud",
    port=8889
)

@app.route('/')
def index():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM siswa")
    data = cursor.fetchall()
    return render_template("index.html", siswa=data)

@app.route('/insert', methods=['POST'])
def insert():
    nama = request.form['nama']
    jurusan = request.form['jurusan']
    email = request.form['email']

    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO siswa (nama, jurusan, email) VALUES (%s, %s, %s)",
        (nama, jurusan, email)
    )
    db.commit()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM siswa WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

@app.route('/edit/<int:id>')
def edit(id):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM siswa WHERE id=%s", (id,))
    data = cursor.fetchone()
    return render_template("edit.html", siswa=data)

@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    nama = request.form['nama']
    jurusan = request.form['jurusan']
    email = request.form['email']

    cursor = db.cursor()
    cursor.execute(
        "UPDATE siswa SET nama=%s, jurusan=%s, email=%s WHERE id=%s",
        (nama, jurusan, email, id)
    )
    db.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)