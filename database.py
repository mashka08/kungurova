import sqlite3
from datetime import datetime

class Database:
    def __init__(self, path="dispenser.db"):
        self.conn = sqlite3.connect(path)
        self.cur = self.conn.cursor()
        self.create_tables()

    @staticmethod
    def now():
        return datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    def create_tables(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pump_time INTEGER,
            distance_limit INTEGER)""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            distance INTEGER,
            has_tank INTEGER,
            time TEXT)""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS dispenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            measurement_id INTEGER REFERENCES measurements(id),
            mode TEXT,
            duration INTEGER,
            time TEXT)""")
        self.cur.execute("""CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            time TEXT)""")
        self.conn.commit()

    def clear_all(self):
        for table in ("dispenses", "measurements", "events", "settings", "sqlite_sequence"):
            self.cur.execute(f"DELETE FROM {table}")
        self.conn.commit()

    def set_settings(self, pump_time, distance_limit):
        self.cur.execute("DELETE FROM settings")
        self.cur.execute("INSERT INTO settings (pump_time, distance_limit) VALUES (?, ?)",
                         (pump_time, distance_limit))
        self.conn.commit()

    def load_settings(self):
        return self.cur.execute("SELECT pump_time, distance_limit FROM settings").fetchone()

    def save_measurement(self, distance, has_tank, time=None):
        self.cur.execute("INSERT INTO measurements (distance, has_tank, time) VALUES (?, ?, ?)",
                         (distance, has_tank, time or self.now()))
        self.conn.commit()
        return self.cur.lastrowid

    def save_dispense(self, measurement_id, mode, duration, time=None):
        self.cur.execute("INSERT INTO dispenses (measurement_id, mode, duration, time) VALUES (?, ?, ?, ?)",
                         (measurement_id, mode, duration, time or self.now()))
        self.conn.commit()

    def log(self, text, time=None):
        self.cur.execute("INSERT INTO events (text, time) VALUES (?, ?)", (text, time or self.now()))
        self.conn.commit()

    def dispense_count(self):
        return self.cur.execute("SELECT COUNT(*) FROM dispenses").fetchone()[0]

    def pump_total(self):
        total = self.cur.execute("SELECT SUM(duration) FROM dispenses").fetchone()[0]
        return total if total else 0

    def get_log(self, n=5):
        return self.cur.execute("SELECT time, text FROM events ORDER BY id DESC LIMIT ?", (n,)).fetchall()

    def dispense_history(self):
        return self.cur.execute("""SELECT dispenses.time, dispenses.mode, dispenses.duration, measurements.distance
                                   FROM dispenses
                                   JOIN measurements ON dispenses.measurement_id = measurements.id""").fetchall()