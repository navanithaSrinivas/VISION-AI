
import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "detection_history.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date_time TEXT,
            source TEXT,
            filename TEXT,
            total_objects INTEGER,
            average_confidence REAL
        )
    """)

    conn.commit()
    conn.close()


def save_history(source, filename, detections):

    if source == "Video" and not detections.empty:

        # Count unique tracked objects.
        if "Tracking ID" in detections.columns:
            total = detections["Tracking ID"].nunique()

        else:
            total = len(detections)

    else:
        total = len(detections)

    if not detections.empty and "Confidence" in detections.columns:
        average = float(detections["Confidence"].mean())
    else:
        average = 0.0

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO history
        (date_time, source, filename, total_objects, average_confidence)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        source,
        filename,
        total,
        average
    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM history ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


def clear_history():

    conn = sqlite3.connect(DB_NAME)

    conn.execute("DELETE FROM history")

    conn.commit()
    conn.close()
