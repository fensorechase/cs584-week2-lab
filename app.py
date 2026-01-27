"""
Health Dashboard - Flask Application Starter
Your task: Follow LAB_GUIDE.md to add form handling!
"""

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# In-memory storage (resets when app restarts)
user_data = {}


@app.route('/')
def index():
    """Home page with time/weekend counter"""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    day_num = datetime.now().weekday()  # Monday=0, Sunday=6
    days_to_weekend = 5 - day_num if day_num < 5 else 0
    
    return render_template('index.html', 
                         time=current_time, 
                         days_to_weekend=days_to_weekend,
                         user_data=user_data)


# TODO: Add /submit route here (see LAB_GUIDE.md Part 3)

@app.route('/submit', methods=['POST'])
def submit():
    """Handle form submission"""
    # Get form data
    name = request.form.get('name', '')
    sleep_hours = request.form.get('sleep_hours', '')
    water_glasses = request.form.get('water_glasses', '')
    age = request.form.get("age", "")
    activity_level = request.form.get("activity_level", "")


    # Store it
    user_data['name'] = name
    user_data['sleep_hours'] = sleep_hours
    user_data['water_glasses'] = water_glasses
    user_data["age"] = age
    user_data["activity_level"] = activity_level

    # Generate feedback
    try:
        hours = float(sleep_hours)

        if hours < 5:
            user_data["feedback"] = "😴 Very low sleep — try to rest more tonight."
        elif hours < 7:   # 5–6.9
            user_data["feedback"] = "⚠️ A bit low — aim for 7+ hours if you can."
        elif hours <= 9:  # 7–9
            user_data["feedback"] = "✅ Great sleep range!"
        else:             # > 9
            user_data["feedback"] = "🛌 Plenty of sleep — nice recovery!"
    except ValueError:
        user_data['feedback'] = "Please enter valid hours."
    
    try:
        water = float(water_glasses)
        age_num = int(age)
        # baseline target
        target = 8
        # activity adjustment
        if activity_level == "medium":
            target += 1
        elif activity_level == "high":
            target += 2

        # age adjustment 
        if age_num >= 60:
            target += 1

        if water < target:
            user_data["water_feedback"] = f"💧 Try to drink a bit more water (target: {target})."
        else:
            user_data["water_feedback"] = f"💦 Great hydration! (target: {target})"
    except ValueError:
        user_data['water_feedback'] = "Please enter valid water amount."

    print("DEBUG - Data stored:", user_data) # <-- Show your collected variable in terminal.
    # ... it's being stored as an in-memory Python dict... it's not going to an API or database yet! We'll work on that in a future lecture.

    # Redirect back to home
    return redirect(url_for('index'))
if __name__ == '__main__':
    app.run(debug=True)