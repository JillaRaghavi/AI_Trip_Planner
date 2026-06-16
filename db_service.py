import sqlite3

DB_NAME = "trips.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT,
        destination TEXT,
        days INTEGER,
        budget TEXT,
        interests TEXT,
        itinerary TEXT
    )
    """)
    conn.commit()
    conn.close()


def save_trip(user_email, destination, days, budget, interests, itinerary):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO trips
        (user_email, destination, days, budget, interests, itinerary)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_email, destination, days, budget, ",".join(interests), itinerary))
    conn.commit()
    conn.close()


def get_trips_by_user(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, destination, days, budget
        FROM trips WHERE user_email = ?
        ORDER BY id DESC
    """, (email,))
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "destination": r[1], "days": r[2], "budget": r[3]} for r in rows]


def get_trip_by_id(trip_id, email):
    conn = get_connection()
    cursor = conn.cursor()
    if email:
        cursor.execute("""
            SELECT * FROM trips WHERE id = ? AND user_email = ?
        """, (trip_id, email))
    else:
        cursor.execute("SELECT * FROM trips WHERE id = ?", (trip_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        raise ValueError("Trip not found")
    return {
        "id": row[0],
        "user_email": row[1],
        "destination": row[2],
        "days": row[3],
        "budget": row[4],
        "interests": row[5].split(","),
        "itinerary": row[6]
    }


def delete_trip(trip_id, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM trips WHERE id = ? AND user_email = ?",
        (trip_id, email)
    )
    conn.commit()
    conn.close()