import eel
from engein.db import init_db
from engein.command import *

# 1. Initialize SQLite3 database and ensure all tables exist
init_db()

# 2. Initialize Eel with web folder
eel.init('www')


# 3. Route default URL to login page
@eel.btl.route('/')
def index():
    return eel.btl.static_file('login.html', root='www')


# 4. Start Desktop Application
if __name__ == '__main__':
    print("Starting MAXXY AI Voice & Desktop Assistant...")
    try:
        eel.start(
            'login.html',
            mode='chrome',
            host='localhost',
            port=8000,
            block=True
        )
    except Exception as e:
        print(f"Chrome start error: {e}. Falling back to default browser...")
        eel.start(
            'login.html',
            mode='default',
            host='localhost',
            port=8000,
            block=True
        )
