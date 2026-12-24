
import sqlite3
from pathlib import Path


class ParcelRepository:
    def __init__(self, db_path="data/parcels.db"):
        self.db_path = db_path
        Path(self.db_path).parent.mkdir(
            parents=True, exist_ok=True
        )
        self.initialize_database()

    def connect(self):
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        with self.connect() as connection:
            connection.execute("PRAGMA foreign_keys = ON")

            connection.execute("""
                CREATE TABLE IF NOT EXISTS parcels (
                    parcel_id TEXT PRIMARY KEY,
                    sender TEXT NOT NULL,
                    receiver TEXT NOT NULL,
                    status TEXT NOT NULL
                )
            """)

    def add_parcel(self, parcel):
        with self.connect() as connection:
            connection.execute(
                """
                INSERT INTO parcels
                (parcel_id, sender, receiver, status)
                VALUES (?, ?, ?, ?)
                """,
                (
                    parcel.parcel_id,
                    parcel.sender,
                    parcel.receiver,
                    parcel.status
                )
            )

    def get_parcel(self, parcel_id):
        with self.connect() as connection:
            cursor = connection.execute(
                "SELECT * FROM parcels WHERE parcel_id = ?",
                (parcel_id,)
            )
            return cursor.fetchone()

    def get_all_parcels(self):
        with self.connect() as connection:
            cursor = connection.execute(
                "SELECT * FROM parcels ORDER BY parcel_id"
            )
            return cursor.fetchall()

    def update_status(self, parcel_id, status):
        with self.connect() as connection:
            cursor = connection.execute(
                """
                UPDATE parcels
                SET status = ?
                WHERE parcel_id = ?
                """,
                (status, parcel_id)
            )
            return cursor.rowcount > 0
