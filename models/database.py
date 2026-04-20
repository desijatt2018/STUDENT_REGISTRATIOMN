"""
models/database.py

Handles all SQLite persistence.
- Uses context managers for safe connection handling.
- Parameterised queries (SECURITY: prevents SQL injection).
- Logging notes for production readiness.
- Encapsulation: internal _create_table is protected.
"""

import sqlite3
from sqlite3 import Error
from typing import List
from models.student import Student


class DatabaseManager:
    """
    Model layer responsible for persistent data storage and retrieval.

    This class manages all interactions with the SQLite database, including
    table creation, data insertion, and data retrieval. It encapsulates
    database access logic to maintain separation of concerns in accordance
    with the Model-View-Controller (MVC) architectural pattern.
    """

    def __init__(self, db_name: str = "students.db"):
        """
        Initialises the database manager and ensures required tables exist.

        Args:
            db_name (str): Name of the SQLite database file used for storage.
                           Defaults to 'students.db'.
        """
        self.__db_name = db_name  # Encapsulated (private)
        self._create_table()

    def get_db_name(self) -> str:
        """
        Returns the name of the database file.

        This public getter provides controlled access to the private
        database name attribute, demonstrating encapsulation in object-
        oriented programming.

        Returns:
            str: The database file name.
        """
        return self.__db_name

    def _create_table(self):
        """
        Creates the students table if it does not already exist.

        This protected method is executed during initialisation to ensure
        that the database schema is available before any insert or retrieval
        operations occur. The table includes integrity constraints to
        maintain data validity, such as NOT NULL fields and a UNIQUE email
        constraint.
        """
        try:
            with sqlite3.connect(self.__db_name) as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS students (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        age INTEGER NOT NULL,
                        email TEXT UNIQUE NOT NULL,
                        course TEXT NOT NULL,
                        enrollment_date TEXT NOT NULL
                    )
                """)
        except Error as e:
            print(f"Database Error (table creation): {e}")

    def insert_student(self, student: Student) -> bool:
        """
        Inserts a new student record into the database.
        """
        try:
            with sqlite3.connect(self.__db_name) as conn:
                data = student.to_dict()
                conn.execute("""
                    INSERT INTO students (name, age, email, course, enrollment_date)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    data["name"],
                    data["age"],
                    data["email"],
                    data["course"],
                    data["enrollment_date"]
                ))
                conn.commit()
                return True
        except Error as e:
            print(f"Insert Error: {e}")
            return False

    def get_all_students(self) -> List[tuple]:
        """
        Retrieves all student records from the database.
        """
        try:
            with sqlite3.connect(self.__db_name) as conn:
                conn.row_factory = sqlite3.Row

                cursor = conn.execute(
                    "SELECT id, name, age, email, course, "
                    "strftime('%d/%m/%Y %H:%M', enrollment_date) AS enrollment_date "
                    "FROM students ORDER BY enrollment_date ASC"
                )

                return [tuple(row) for row in cursor.fetchall()]

        except Error as e:
            print(f"Retrieval Error: {e}")
            return []

    def delete_student(self, student_id: int) -> bool:
        """
        Delete a student record by primary key.

        - Uses parameterized query to prevent SQL injection.
        - Returns True if a row was actually deleted (rowcount > 0).
        - This is a destructive operation - confirmation must happen in the View/Controller.
        - Encapsulated: does not expose raw SQL to other layers.
        """
        try:
            with sqlite3.connect(self.__db_name) as conn:
                cursor = conn.execute(
                    "DELETE FROM students WHERE id = ?",
                    (student_id,)
                )
                conn.commit()
                return cursor.rowcount > 0

        except Error as e:
            print(f"Database Error - Delete ID {student_id}: {e}")
            return False

    def close(self):
        """
        Performs explicit cleanup actions.

        Although SQLite connections are automatically closed when using
        context managers, this method provides a clear lifecycle hook and
        supports good resource-management practices.
        """
        print(f"Closing connection to {self.get_db_name()}")