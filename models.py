from flask_mysqldb import MySQL
from flask import current_app

# Initialize MySQL
mysql = MySQL()

def create_tables():
    # Make sure the mysql connection uses the application context
    with current_app.app_context():
        cursor = mysql.connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            available_from VARCHAR(5) NOT NULL,  # Format: HH:MM
            available_to VARCHAR(5) NOT NULL     # Format: HH:MM
        )
        """)
        mysql.connection.commit()
