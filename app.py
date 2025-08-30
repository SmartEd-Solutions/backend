from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error
from datetime import datetime

app = Flask(__name__)


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',       
    'password': 'Obuskid@$2002',       
    'database': 'school_mgmt'
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)
    return conn

def ok(data=None):
    return jsonify({'status': 'ok', 'data': data}), 200

def err(message, code=400):
    return jsonify({'status': 'error', 'message': message}), code

@app.route('/students', methods=['POST'])
def create_student():
    payload = request.json or {}
    first_name = payload.get('first_name')
    last_name = payload.get('last_name')
    student_class = payload.get('class')
    roll_no = payload.get('roll_no')

    if not (first_name and last_name and student_class):
        return err('first_name, last_name and class are required')

    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
              "INSERT INTO students (first_name, last_name, class, roll_no) VALUES (%s,%s,%s,%s)",
            (first_name, last_name, student_class, roll_no)
        )
        conn.commit()
        student_id = cur.lastrowid
        cur.close()
        conn.close()
        return ok({'id': student_id})
    except Error as e:
        return err(str(e), 500)

@app.route('/students', methods=['GET'])
def list_students():
    cls = request.args.get('class')
    try:
        conn = get_db()
        cur = conn.cursor(dictionary=True)
        if cls:
            cur.execute("SELECT * FROM students WHERE class=%s ORDER BY last_name, first_name", (cls,))
        else:
            cur.execute("SELECT * FROM students ORDER BY class, last_name, first_name")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return ok(rows)
    except Error as e:
        return err(str(e), 500)
   

@app.route('/teachers', methods=['POST'])
def create_teacher():
    payload = request.json or {}
    fn = payload.get('first_name'); ln = payload.get('last_name'); subject = payload.get('subject')
    if not (fn and ln):
        return err('first_name and last_name required')
    try:
        conn = get_db(); cur = conn.cursor()
        cur.execute("INSERT INTO teachers (first_name, last_name, subject) VALUES (%s,%s,%s)", (fn,ln,subject))
        conn.commit()
        tid = cur.lastrowid
        cur.close(); conn.close()
        return ok({'id': tid})
    except Error as e:
        return err(str(e), 500)
