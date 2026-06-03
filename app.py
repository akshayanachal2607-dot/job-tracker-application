from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database table
def init_db():
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS jobs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT,
            role TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Home Page
@app.route('/')
def home():
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobs")
    jobs = cur.fetchall()
    conn.close()
    return render_template("home.html", jobs=jobs)

# Add Job
@app.route('/add', methods=['GET', 'POST'])
def add_job():
    if request.method == 'POST':
        company = request.form['company']
        role = request.form['role']
        status = request.form['status']

        conn = sqlite3.connect("jobs.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO jobs (company, role, status) VALUES (?, ?, ?)",
                    (company, role, status))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template("add_job.html")

# Delete Job
@app.route('/delete/<int:id>')
def delete_job(id):
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM jobs WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Edit Job
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_job(id):
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    if request.method == 'POST':
        company = request.form['company']
        role = request.form['role']
        status = request.form['status']

        cur.execute("UPDATE jobs SET company=?, role=?, status=? WHERE id=?",
                    (company, role, status, id))
        conn.commit()
        conn.close()
        return redirect('/')

    cur.execute("SELECT * FROM jobs WHERE id=?", (id,))
    job = cur.fetchone()
    conn.close()
    return render_template("edit_job.html", job=job)

if __name__ == '__main__':
    app.run(debug=True)