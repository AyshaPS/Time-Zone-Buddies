from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

class Config:
    # Database configuration
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')  # Default value in case it's not set in .env
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'default_password')  # Default if not found
    MYSQL_DB = os.getenv('MYSQL_DB', 'timezone_buddies_db')

    # Flask-Mail settings for Gmail
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587  # For TLS
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False  # SSL is not needed with port 587
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')  # Get from .env file
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')  # Get from .env file
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_USERNAME')  # Default sender (same as username)

