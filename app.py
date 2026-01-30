from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# In-memory storage (resets when app restarts)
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
    # 1. Retrieve data from form
    name = request.form.get('name', '')
    sleep_hours = request.form.get('sleep_hours', '')
    water_glasses = request.form.get('water_glasses', '0')
    
    # 2. Store in dictionary
    user_data['name'] = name
    user_data['sleep_hours'] = sleep_hours
    user_data['water_glasses'] = water_glasses
    
    # 3. Enhanced Feedback Logic (Challenges 1 & 5)
    try:
        # Sleep Feedback
        hours = float(sleep_hours)
        if hours < 5:
            user_data['sleep_feedback'] = "❌ Critically low sleep. Prioritize rest today!"
        elif 5 <= hours < 7:
            user_data['sleep_feedback'] = "⚠️ A bit low. Aim for 7-9 hours."
        elif 7 <= hours <= 9:
            user_data['sleep_feedback'] = "✅ Perfect sleep amount!"
        else:
            user_data['sleep_feedback'] = "😴 Oversleeping can sometimes leave you groggy!"

        # Water Feedback
        water = int(water_glasses)
        if water < 8:
            user_data['water_feedback'] = f"💧 Hydration alert: You're {8 - water} glasses short of the daily goal."
        else:
            user_data['water_feedback'] = "✅ You're a hydration hero!"
            
    except ValueError:
        user_data['sleep_feedback'] = "Please enter valid numbers."

    # 4. Redirect (PRG Pattern)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)