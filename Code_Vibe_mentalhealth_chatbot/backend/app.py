#Flask App with MySQL

from flask import Flask, render_template, request, jsonify
import mysql.connector
from chatbot_logic import analyze_mood

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",        # your MySQL username
    password="@Kenya2060",  # your MySQL password
    database="mentalhealth_chatbot"
)
cursor = db.cursor()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form['message']
    mood, recommendation = analyze_mood(user_input)

    # Save to DB
    query = "INSERT INTO mood_responses (user_input, mood, recommendation) VALUES (%s, %s, %s)"
    cursor.execute(query, (user_input, mood, recommendation))
    db.commit()

    return jsonify({"mood": mood, "recommendation": recommendation})

if __name__ == "__main__":
    app.run(debug=True)
