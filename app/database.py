import sqlite3
from typing import Generator

class DatabaseError(Exception):
    pass

class DatabaseConnection:
    def __init__(self, db_name="tasks.db"):
        self.db_name = db_name
        self.conn = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_name)
        self.conn.execute("PRAGMA foreign_keys = ON")
        return self.conn

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if exc_type is not None:
                self.conn.rollback()

                if issubclass(exc_type, sqlite3.Error):
                    raise DatabaseError("Database operation failed") from exc_val
        finally:
            if self.conn:
                self.conn.close()      


class TaskDatabase:
    def __init__(self, db_name="tasks.db"):
        self.db_name = db_name
        self.create_table()

    def create_table(self):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0,
                    user_id INTEGER REFERENCES users(id) 
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )
            """)
            conn.commit()

    def create_user(self, username: str, email: str, password: str) -> dict | None:
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, password)
            )
            conn.commit()
            return {
                "id": cursor.lastrowid,
                "username": username,
                "email": email
            }

    def get_user_by_email(self, email: str) -> dict | None:
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, username, email, password FROM users WHERE email = ?",
                (email,)
            )
            row = cursor.fetchone()
            if row: 
                return {
                    "id": row[0],
                    "username": row[1],
                    "email": row[2],
                    "password": row[3]
                }
            return None

    def create_task(self, title: str,  user_id: int, completed: bool = False) -> dict | None:
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO tasks (title, user_id, completed) VALUES (?, ?, ?)",
                (title, user_id, int(completed)),
            )
            conn.commit()
            return {
                "id": cursor.lastrowid,
                "title": title,
                "completed": completed,
                "user_id": user_id
            }

    def get_user_tasks(self, user_id: int):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT id, title, completed FROM tasks WHERE user_id = ?",
                (user_id,)
            )

            rows = cursor.fetchall()

            return [
                {
                "id": row[0],
                "title": row[1],
                "completed": bool(row[2]),
                "user_id": user_id
                }
                for row in rows
            ]

    def get_all_tasks(self, user_id: int, completed: bool | None = None, search: str | None = None, limit: int = 10, skip: int = 0):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()

            query = "SELECT * FROM tasks WHERE user_id = ?"
            conditions = []
            params = [user_id]

            if completed is not None:
                conditions.append("completed = ?")
                params.append(int(completed))

            if search:
                conditions.append("LOWER(title) LIKE LOWER(?)")
                params.append(f"%{search}%")

            if conditions:
                query += " AND " + " AND ".join(conditions)

            query += " LIMIT ? OFFSET ?"
            params.extend([limit, skip])
            cursor.execute(query, params)
            rows = cursor.fetchall()

            return [
                {"id": row[0], "title": row[1], "completed": bool(row[2]), "user_id": row[3]}
                for row in rows
            ]

    def get_task(self, task_id: int, user_id: int):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id,user_id))
            row = cursor.fetchone()
            if not row:
                return None
            return {"id": row[0], "title": row[1], "completed": bool(row[2]), "user_id": row[3]}

    def update_task(self, user_id: int, task_id: int, title: str = None, completed: bool = None):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id))
            row = cursor.fetchone()
            if row is None:
                return None

            updates = []
            params = [] 

            if title is not None:
                updates.append("title = ?")
                params.append(title)

            if completed is not None:
                updates.append("completed = ?")
                params.append(int(completed))

            if updates:
                set_clause = ", ".join(updates)
                query = f"UPDATE tasks SET {set_clause} WHERE id = ? AND user_id = ?"
                params.extend([task_id, user_id])
                cursor.execute(query, params)
                conn.commit()

            cursor.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id))
            updated_row = cursor.fetchone()
            
            return {
                "id": updated_row[0],
                "title": updated_row[1],
                "completed": bool(updated_row[2]),
                "user_id": updated_row[3]
            }

    def delete_task(self, user_id: int, task_id: int):
        with DatabaseConnection(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id))
            row = cursor.fetchone()
            if row is None:
                return False
            cursor.execute(
                "DELETE FROM tasks WHERE id = ? AND user_id = ?",
                (task_id, user_id)
            )
            conn.commit()
            return True


# Placed at the bottom so TaskDatabase is already declared!
def get_db() -> Generator[TaskDatabase, None, None]:
    db = TaskDatabase("tasks.db")
    try:
        yield db
    finally:
        pass

user = TaskDatabase("tasks.db")

user1 = user.create_task("OOP",3,False)
user1 = user.create_task("HTTP",3,True)
user1 = user.create_task("LLMS",3,True)
user1 = user.create_task("RAG",3,False)
user1 = user.create_task("CNN",3,True)

print("Done succfully added user task")