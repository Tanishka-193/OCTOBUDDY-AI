import pandas as pd
import os
import random
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "octobuddy_neural_master_2026"

# Internal Memory User DB
users = {"admin@octo.com": {"name": "Master Explorer", "password": generate_password_hash("123")}}

def get_db():
    path = os.path.join('data', 'study_data.csv')
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame({'topic': ['System'], 'content': ['Database missing.'], 'category': ['Error']})

@app.route('/')
def gateway():
    if session.get('auth'): return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.json
        user = users.get(data.get('email'))
        if user and check_password_hash(user['password'], data.get('password')):
            session['auth'], session['name'] = True, user['name']
            return jsonify({"success": True, "redirect": "/dashboard"})
        return jsonify({"success": False, "message": "Invalid Neural Key"})
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        data = request.json
        users[data.get('email')] = {"name": data.get('name'), "password": generate_password_hash(data.get('password'))}
        return jsonify({"success": True, "redirect": "/login"})
    return render_template('signup.html')

@app.route('/dashboard')
def dashboard():
    if not session.get('auth'): return redirect(url_for('login'))
    return render_template('index.html', name=session.get('name'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# API: Study Engine & Quiz Generator
@app.route('/api/ask', methods=['POST'])
def ask():
    query = request.json.get('query', '').strip().lower()
    df = get_db()
    match = df[df['topic'].str.contains(query, case=False, na=False)]
    if not match.empty:
        return jsonify({"success": True, "topic": match.iloc[0]['topic'], "content": match.iloc[0]['content']})
    return jsonify({"success": False})

@app.route('/api/generate_quiz', methods=['GET'])
def generate_quiz():
    df = get_db()
    if len(df) < 3: return jsonify({"success": False})
    # Pick 3 random topics for the quiz
    questions = df.sample(n=3).to_dict(orient='records')
    return jsonify({"success": True, "quiz": questions})

if __name__ == '__main__':
    app.run(debug=True, port=3000)