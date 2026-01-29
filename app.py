"""
Health Dashboard - Flask Application
Part 5 Challenges + Exercise Tracking Feature Complete
"""

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# In-memory storage for user data
user_data = {}

@app.route('/')
def index():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    day_num = datetime.now().weekday()
    days_to_weekend = 5 - day_num if day_num < 5 else 0
    
    return render_template('index.html', 
                         time=current_time, 
                         days_to_weekend=days_to_weekend,
                         user_data=user_data)

@app.route('/submit', methods=['POST'])
def submit():
    """Handle form submission with health tracking"""
    # Get form data
    name = request.form.get('name', '')
    sleep_hours = request.form.get('sleep_hours', '')
    water_glasses = request.form.get('water_glasses', '')
    exercise_minutes = request.form.get('exercise_minutes', '')  # Challenge 4: Exercise tracking
    
    # Store it (Challenge 2: Values persist because we pass user_data to template)
    user_data['name'] = name
    user_data['sleep_hours'] = sleep_hours
    user_data['water_glasses'] = water_glasses
    user_data['exercise_minutes'] = exercise_minutes  # Challenge 4
    
    # Generate sleep feedback
    try:
        hours = float(sleep_hours)
        if hours < 7:
            user_data['sleep_feedback'] = "⚠️ Try to get more sleep!"
        else:
            user_data['sleep_feedback'] = "✅ Great sleep!"
    except ValueError:
        user_data['sleep_feedback'] = "Please enter valid hours."
    
    # Challenge 1: Generate water feedback
    try:
        glasses = int(water_glasses)
        if glasses < 8:
            user_data['water_feedback'] = "💧 Try to drink more water! Aim for 8 glasses."
        else:
            user_data['water_feedback'] = "✅ Excellent hydration!"
    except ValueError:
        user_data['water_feedback'] = "Please enter valid number of glasses."
    
    # Challenge 4: Generate exercise feedback
    try:
        minutes = int(exercise_minutes)
        if minutes == 0:
            user_data['exercise_feedback'] = "😞 No exercise today. Try to move a bit!"
        elif minutes < 30:
            user_data['exercise_feedback'] = "🏃 Good start! Try to reach 30 minutes daily."
        else:
            user_data['exercise_feedback'] = "✅ Excellent! You're meeting exercise guidelines."
    except ValueError:
        user_data['exercise_feedback'] = "Please enter valid minutes."
    
    print("DEBUG - Data stored:", user_data)

    # Redirect back to home
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)