from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect():
    return sqlite3.connect('database.db')

def _get_departments(con):
    cur = con.cursor()
    cur.execute("SELECT id, name FROM departments")
    return cur.fetchall()

@app.route('/departments', methods=['GET'])
def get_departments():
    with connect() as con:
        _departments = _get_departments(con)
        return render_template('departments/index.html', departments=_departments)

@app.route('/departments/new', methods=['GET'])
def new_department():
    return render_template('departments/new.html', error=None)

@app.route('/departments/new', methods=['POST'])
def add_department():
    _body = request.form
    with connect() as con:
        try:
            cur = con.cursor()
            cur.execute('INSERT INTO departments (name) VALUES (?)',
                        (_body.get('name'), ))
            con.commit()
            return redirect('/departments')
        except Exception as e:
            con.rollback()
            return render_template('departments/new.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True)
