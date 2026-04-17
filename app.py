from flask import Flask, request, jsonify
import sqlite3
from database import init_db, DB_NAME

app = Flask(__name__)
init_db()

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- USER REGISTER ----------------
@app.route('/api/user/register', methods=['POST'])
def register_user():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                       (data['username'], data['password']))
        conn.commit()
        return jsonify({"message": "User registered successfully"}), 201
    except:
        return jsonify({"message": "Username already exists"}), 400
    finally:
        conn.close()

# ---------------- USER LOGIN ----------------
@app.route('/api/user/login', methods=['POST'])
def login_user():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (data['username'], data['password']))
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful", "user_id": user["id"]}), 200
    return jsonify({"message": "Invalid credentials"}), 401

# ---------------- GET SERVICES ----------------
@app.route('/api/services', methods=['GET'])
def get_services():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services")
    services = cursor.fetchall()
    conn.close()
    return jsonify([dict(s) for s in services]), 200

# ---------------- BOOK SERVICE ----------------
@app.route('/api/bookings', methods=['POST'])
def book_service():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bookings (user_id, name, contact, service, date, state, city, address)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (data['user_id'], data['name'], data['contact'], data['service'],
          data['date'], data['state'], data['city'], data['address']))

    conn.commit()
    conn.close()
    return jsonify({"message": "Service booked successfully"}), 201

# ---------------- USER BOOKINGS ----------------
@app.route('/api/user/bookings/<int:user_id>', methods=['GET'])
def user_bookings(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bookings WHERE user_id=?", (user_id,))
    bookings = cursor.fetchall()
    conn.close()
    return jsonify([dict(b) for b in bookings]), 200

# ---------------- ADMIN LOGIN ----------------
@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM admins WHERE username=? AND password=?",
                   (data['username'], data['password']))
    admin = cursor.fetchone()
    conn.close()

    if admin:
        return jsonify({"message": "Admin login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401

# ---------------- ADMIN VIEW BOOKINGS ----------------
@app.route('/api/admin/bookings', methods=['GET'])
def admin_view_bookings():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bookings")
    bookings = cursor.fetchall()
    conn.close()
    return jsonify([dict(b) for b in bookings]), 200

# ---------------- ACCEPT BOOKING ----------------
@app.route('/api/bookings/<int:id>/accept', methods=['PUT'])
def accept_booking(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE bookings SET status='Accepted' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Booking accepted"}), 200

# ---------------- FINISH BOOKING ----------------
@app.route('/api/bookings/<int:id>/finish', methods=['PUT'])
def finish_booking(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE bookings SET status='Finished' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Booking marked as finished"}), 200

# ---------------- DELETE BOOKING ----------------
@app.route('/api/bookings/<int:id>', methods=['DELETE'])
def delete_booking(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bookings WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Booking deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
