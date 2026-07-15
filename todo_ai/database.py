import sqlite3
from typing import Dict, List, Any
from config import DB_FILE
from logger import app_logger
import json
import uuid
import datetime

class Database:
    def __init__(self):
        self.db_file = DB_FILE
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_file, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Create Tasks table
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS tasks (
                        id TEXT PRIMARY KEY,
                        title TEXT NOT NULL,
                        description TEXT,
                        category TEXT,
                        tags TEXT,
                        priority TEXT,
                        status TEXT,
                        due_date TEXT,
                        due_time TEXT,
                        estimated_time TEXT,
                        created_date TEXT,
                        last_modified_date TEXT,
                        completion_date TEXT,
                        notes TEXT,
                        color_label TEXT,
                        is_deleted BOOLEAN DEFAULT 0,
                        is_archived BOOLEAN DEFAULT 0,
                        is_pinned BOOLEAN DEFAULT 0,
                        is_favorite BOOLEAN DEFAULT 0
                    )
                ''')

                # Create History table
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS history (
                        id TEXT PRIMARY KEY,
                        timestamp TEXT,
                        action TEXT,
                        task_id TEXT,
                        task_title TEXT,
                        previous_values TEXT,
                        updated_values TEXT
                    )
                ''')

                # Create Settings table
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS settings (
                        key TEXT PRIMARY KEY,
                        value TEXT
                    )
                ''')
                conn.commit()
            app_logger.info("Database initialized successfully.")
        except Exception as e:
            app_logger.error(f"Error initializing database: {e}")

    def execute_query(self, query: str, parameters: tuple = ()) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, parameters)
            if query.strip().upper().startswith(("INSERT", "UPDATE", "DELETE")):
                conn.commit()
                return []
            return cursor.fetchall()

    def add_task(self, task_data: Dict[str, Any]) -> str:
        task_id = str(uuid.uuid4())
        now = datetime.datetime.now().isoformat()
        
        query = '''
            INSERT INTO tasks (
                id, title, description, category, tags, priority, status, 
                due_date, due_time, estimated_time, created_date, last_modified_date, color_label
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''
        params = (
            task_id,
            task_data.get('title'),
            task_data.get('description', ''),
            task_data.get('category', 'Other'),
            task_data.get('tags', ''),
            task_data.get('priority', 'Medium'),
            task_data.get('status', 'Pending'),
            task_data.get('due_date', ''),
            task_data.get('due_time', ''),
            task_data.get('estimated_time', ''),
            now,
            now,
            task_data.get('color_label', '#FFFFFF')
        )
        self.execute_query(query, params)
        self.log_history("CREATED", task_id, task_data.get('title'), {}, task_data)
        return task_id

    def update_task(self, task_id: str, diff_data: Dict[str, Any], old_data: Dict[str, Any]):
        now = datetime.datetime.now().isoformat()
        diff_data['last_modified_date'] = now
        
        set_clause = ", ".join([f"{k} = ?" for k in diff_data.keys()])
        params = list(diff_data.values()) + [task_id]
        
        query = f"UPDATE tasks SET {set_clause} WHERE id = ?"
        self.execute_query(query, tuple(params))
        
        self.log_history("UPDATED", task_id, diff_data.get('title', old_data.get('title')), old_data, diff_data)

    def delete_task(self, task_id: str, title: str, soft: bool = True):
        if soft:
            self.execute_query("UPDATE tasks SET is_deleted = 1, last_modified_date = ? WHERE id = ?", 
                               (datetime.datetime.now().isoformat(), task_id))
            self.log_history("DELETED", task_id, title, {}, {'is_deleted': True})
        else:
            self.execute_query("DELETE FROM tasks WHERE id = ?", (task_id,))
            self.log_history("PERM_DELETED", task_id, title, {}, {})

    def restore_task(self, task_id: str, title: str):
        self.execute_query("UPDATE tasks SET is_deleted = 0, last_modified_date = ? WHERE id = ?", 
                           (datetime.datetime.now().isoformat(), task_id))
        self.log_history("RESTORED", task_id, title, {'is_deleted': True}, {'is_deleted': False})

    def complete_task(self, task_id: str, title: str):
        now = datetime.datetime.now().isoformat()
        self.execute_query("UPDATE tasks SET status = 'Completed', completion_date = ?, last_modified_date = ? WHERE id = ?", 
                           (now, now, task_id))
        self.log_history("COMPLETED", task_id, title, {'status': 'Pending'}, {'status': 'Completed'})

    def get_tasks(self, include_deleted=False) -> List[Dict[str, Any]]:
        query = "SELECT * FROM tasks"
        if not include_deleted:
            query += " WHERE is_deleted = 0"
        query += " ORDER BY created_date DESC"
        
        rows = self.execute_query(query)
        return [dict(row) for row in rows]
        
    def log_history(self, action: str, task_id: str, task_title: str, prev_vals: dict, updated_vals: dict):
        history_id = str(uuid.uuid4())
        now = datetime.datetime.now().isoformat()
        query = '''
            INSERT INTO history (id, timestamp, action, task_id, task_title, previous_values, updated_values)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        '''
        params = (
            history_id, now, action, task_id, task_title,
            json.dumps(prev_vals), json.dumps(updated_vals)
        )
        self.execute_query(query, params)

db = Database()
