import sqlite3
from datetime import datetime

DB_NAME = "femur_ai.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT,
            doctor_name TEXT,
            slices INTEGER,
            rod_size INTEGER,
            confidence REAL,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_record(patient_id, doctor_name, slices, rod_size, confidence):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO patients
        (patient_id, doctor_name, slices, rod_size, confidence, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        patient_id,
        doctor_name,
        slices,
        rod_size,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

def get_all_records():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records