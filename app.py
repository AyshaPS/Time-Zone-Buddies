from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
from models import mysql, create_tables
from datetime import datetime

app = Flask(__name__)
app.config.from_object('config.Config')

# Initialize MySQL
mysql.init_app(app)

# Initialize Flask-Mail
mail = Mail(app)

# Create the database tables
with app.app_context():  # Ensure application context is used for creating tables
    create_tables()

# Home route to display the form
@app.route('/', methods=['GET', 'POST'])
def index():
    suggested_time = None  # Initialize the variable for suggested time
    if request.method == 'POST':
        name1 = request.form['name1']
        email1 = request.form['email1']
        available_from1 = request.form['available_from1']
        available_to1 = request.form['available_to1']

        name2 = request.form['name2']
        email2 = request.form['email2']
        available_from2 = request.form['available_from2']
        available_to2 = request.form['available_to2']

        # Save users to the database
        conn = mysql.connection
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users (name, email, available_from, available_to)
        VALUES (%s, %s, %s, %s), (%s, %s, %s, %s)
        """, (name1, email1, available_from1, available_to1, name2, email2, available_from2, available_to2))
        
        conn.commit()
        conn.close()

        # Suggest a time that works for both users
        suggested_time = get_suggested_time(available_from1, available_to1, available_from2, available_to2)

        # Send emails to both users
        send_email(email1, suggested_time, name1)
        send_email(email2, suggested_time, name2)

        flash('The time has been suggested and emails have been sent!', 'success')
        return render_template('index.html', suggested_time=suggested_time)  # Pass suggested time to the template

    return render_template('index.html', suggested_time=suggested_time)

# Function to suggest a suitable time based on the two users' available times
def get_suggested_time(from1, to1, from2, to2):
    # Assuming available_from and available_to are in the format HH:MM
    available_start1 = datetime.strptime(from1, "%H:%M")
    available_end1 = datetime.strptime(to1, "%H:%M")
    available_start2 = datetime.strptime(from2, "%H:%M")
    available_end2 = datetime.strptime(to2, "%H:%M")

    # Find the intersection of both available times
    latest_start = max(available_start1, available_start2)
    earliest_end = min(available_end1, available_end2)

    if latest_start < earliest_end:
        return latest_start.strftime("%H:%M")
    else:
        return "No suitable time found"

# Function to send an email to the user
def send_email(to_email, suggested_time, name):
    msg = Message(f"Suggested meeting time", recipients=[to_email])
    msg.body = f"Hi {name},\n\nThe suggested meeting time is {suggested_time}.\nPlease confirm if this works for you.\n\nBest regards,\nTimezone Buddies"
    mail.send(msg)

if __name__ == '__main__':
    app.secret_key = 'mits@123'
    app.run(debug=True)
