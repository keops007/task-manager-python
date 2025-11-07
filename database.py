import sqlite3
from datetime import datetime
from typing import List, Optional, Dict

class TaskDatabase:
    def __init__(self, db_name="tasks.db"):
        self.db_name = db_name
        self.create_table()

    def get_connection(self):
        """Creează o conexiune la baza de date"""
        return sqlite3.connect(self.db_name)

    def create_table(self):
        """Creează tabela tasks dacă nu există"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                completed INTEGER DEFAULT 0,
                created_at TEXT NOT NULL,
                completed_at TEXT,
                priority TEXT DEFAULT 'normal',
                category TEXT DEFAULT 'general'
            )
        ''')

        conn.commit()
        conn.close()

    def add_task(self, description: str, priority: str = 'normal', category: str = 'general') -> int:
        """Adaugă un task nou în baza de date"""
        conn = self.get_connection()
        cursor = conn.cursor()

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute('''
            INSERT INTO tasks (description, completed, created_at, priority, category)
            VALUES (?, 0, ?, ?, ?)
        ''', (description, created_at, priority, category))

        task_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return task_id

    def get_all_tasks(self) -> List[Dict]:
        """Returnează toate task-urile"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, description, completed, created_at, completed_at, priority, category
            FROM tasks
            ORDER BY completed ASC, created_at DESC
        ''')

        tasks = []
        for row in cursor.fetchall():
            tasks.append({
                'id': row[0],
                'description': row[1],
                'completed': bool(row[2]),
                'created_at': row[3],
                'completed_at': row[4],
                'priority': row[5],
                'category': row[6]
            })

        conn.close()
        return tasks

    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """Returnează un task specific după ID"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, description, completed, created_at, completed_at, priority, category
            FROM tasks
            WHERE id = ?
        ''', (task_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                'id': row[0],
                'description': row[1],
                'completed': bool(row[2]),
                'created_at': row[3],
                'completed_at': row[4],
                'priority': row[5],
                'category': row[6]
            }
        return None

    def update_task(self, task_id: int, description: str, priority: str, category: str) -> bool:
        """Actualizează un task"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE tasks
            SET description = ?, priority = ?, category = ?
            WHERE id = ?
        ''', (description, priority, category, task_id))

        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()

        return rows_affected > 0

    def complete_task(self, task_id: int) -> bool:
        """Marchează un task ca finalizat"""
        conn = self.get_connection()
        cursor = conn.cursor()

        completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute('''
            UPDATE tasks
            SET completed = 1, completed_at = ?
            WHERE id = ?
        ''', (completed_at, task_id))

        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()

        return rows_affected > 0

    def uncomplete_task(self, task_id: int) -> bool:
        """Marchează un task ca nefinalizat"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE tasks
            SET completed = 0, completed_at = NULL
            WHERE id = ?
        ''', (task_id,))

        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()

        return rows_affected > 0

    def delete_task(self, task_id: int) -> bool:
        """Șterge un task"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))

        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()

        return rows_affected > 0

    def delete_completed_tasks(self) -> int:
        """Șterge toate task-urile finalizate"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM tasks WHERE completed = 1')

        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()

        return rows_affected

    def get_statistics(self) -> Dict:
        """Returnează statistici despre task-uri"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT COUNT(*) FROM tasks')
        total = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM tasks WHERE completed = 1')
        completed = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM tasks WHERE completed = 0')
        pending = cursor.fetchone()[0]

        conn.close()

        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }

    def search_tasks(self, query: str) -> List[Dict]:
        """Caută task-uri după descriere"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, description, completed, created_at, completed_at, priority, category
            FROM tasks
            WHERE description LIKE ?
            ORDER BY completed ASC, created_at DESC
        ''', (f'%{query}%',))

        tasks = []
        for row in cursor.fetchall():
            tasks.append({
                'id': row[0],
                'description': row[1],
                'completed': bool(row[2]),
                'created_at': row[3],
                'completed_at': row[4],
                'priority': row[5],
                'category': row[6]
            })

        conn.close()
        return tasks
