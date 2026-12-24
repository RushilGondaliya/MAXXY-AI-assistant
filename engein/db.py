import sqlite3
import os

DB_NAME = "maxxy.db"


def get_db():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # 1. Users table (stores user email, password, name, and registration time)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100),
            email VARCHAR(150) UNIQUE,
            password VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # 2. System commands table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sys_commands (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) UNIQUE,
            path VARCHAR(1000)
        )
    ''')

    # 3. Web commands table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS web_commands (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) UNIQUE,
            url VARCHAR(1000)
        )
    ''')

    # 4. Settings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS settings (
            key VARCHAR(100) PRIMARY KEY,
            value TEXT
        )
    ''')

    # Seed initial web commands if not present
    default_web = [
        ('Google', 'https://google.com'),
        ('Youtube', 'https://youtube.com'),
        ('Canva', 'https://canva.com'),
        ('Facebook', 'https://facebook.com'),
        ('GitHub', 'https://github.com'),
        ('ChatGPT', 'https://chat.openai.com')
    ]
    for name, url in default_web:
        cursor.execute("INSERT OR IGNORE INTO web_commands (name, url) VALUES (?, ?)", (name, url))

    # Seed initial system commands if not present
    default_sys = [
        ('Notepad', 'notepad.exe'),
        ('Calculator', 'calc.exe'),
        ('Paint', 'mspaint.exe'),
        ('Command Prompt', 'cmd.exe'),
        ('Task Manager', 'taskmgr.exe'),
        ('File Explorer', 'explorer.exe'),
        ('VS Code', 'code')
    ]
    for name, path in default_sys:
        cursor.execute("INSERT OR IGNORE INTO sys_commands (name, path) VALUES (?, ?)", (name, path))

    conn.commit()
    conn.close()
    print("Database initialized successfully.")


def register_user(name, email, password):
    email = (email or "").strip().lower()
    password = (password or "").strip()
    name = (name or "").strip()

    if not email or not password:
        return {"status": "error", "message": "Email and password cannot be empty."}

    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id FROM users WHERE LOWER(email) = ?", (email,))
        existing = cursor.fetchone()
        if existing:
            return {"status": "error", "message": "Email already registered. Please sign in."}

        display_name = name if name else email.split('@')[0].capitalize()
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (display_name, email, password)
        )
        conn.commit()
        return {
            "status": "success",
            "message": f"Welcome {display_name}! Registration successful.",
            "user": {"name": display_name, "email": email}
        }
    except Exception as e:
        return {"status": "error", "message": f"Database error: {str(e)}"}
    finally:
        conn.close()


def login_user(email, password):
    email = (email or "").strip().lower()
    password = (password or "").strip()

    if not email or not password:
        return {"status": "error", "message": "Please enter both email and password."}

    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, name, email, password FROM users WHERE LOWER(email) = ?", (email,))
        user = cursor.fetchone()

        if user:
            if user["password"] == password:
                return {
                    "status": "success",
                    "message": f"Welcome back, {user['name']}!",
                    "user": {"id": user["id"], "name": user["name"], "email": user["email"]}
                }
            else:
                return {"status": "error", "message": "Incorrect password. Please try again."}
        else:
            # If user does not exist yet upon login, register them automatically into the database
            display_name = email.split('@')[0].capitalize()
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (display_name, email, password)
            )
            conn.commit()
            return {
                "status": "success",
                "message": f"Account created and logged in! Welcome, {display_name}.",
                "user": {"name": display_name, "email": email}
            }
    except Exception as e:
        return {"status": "error", "message": f"Database error: {str(e)}"}
    finally:
        conn.close()


def get_all_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, created_at FROM users ORDER BY id DESC")
    users = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return users


def get_commands():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, path FROM sys_commands ORDER BY name")
    sys_cmds = [dict(row) for row in cursor.fetchall()]

    cursor.execute("SELECT id, name, url FROM web_commands ORDER BY name")
    web_cmds = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return {"sys_commands": sys_cmds, "web_commands": web_cmds}


def add_command(cmd_type, name, target):
    name = (name or "").strip()
    target = (target or "").strip()

    if not name or not target:
        return {"status": "error", "message": "Name and target path/url cannot be empty."}

    conn = get_db()
    cursor = conn.cursor()
    try:
        if cmd_type == "sys":
            cursor.execute("INSERT OR REPLACE INTO sys_commands (name, path) VALUES (?, ?)", (name, target))
        else:
            if not target.startswith("http://") and not target.startswith("https://"):
                target = "https://" + target
            cursor.execute("INSERT OR REPLACE INTO web_commands (name, url) VALUES (?, ?)", (name, target))
        conn.commit()
        return {"status": "success", "message": f"Shortcut '{name}' saved successfully!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()


def delete_command(cmd_type, cmd_id):
    conn = get_db()
    cursor = conn.cursor()
    try:
        table = "sys_commands" if cmd_type == "sys" else "web_commands"
        cursor.execute(f"DELETE FROM {table} WHERE id = ?", (cmd_id,))
        conn.commit()
        return {"status": "success", "message": "Shortcut deleted successfully!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
