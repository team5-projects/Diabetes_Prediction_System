from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import pickle
import numpy as np
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'change-this-secret'  # Replace with a strong random key in production

MODEL_PATH = 'model.pkl'
DB_PATH = 'users.db'

# Try to load model at startup (if present)
model = None
if os.path.exists(MODEL_PATH):
	with open(MODEL_PATH, 'rb') as f:
		model = pickle.load(f)


def init_db():
	"""Create the users table if it doesn't exist."""
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute('''
		CREATE TABLE IF NOT EXISTS users (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			username TEXT UNIQUE NOT NULL,
			password TEXT NOT NULL
		)
	''')
	conn.commit()
	conn.close()


init_db()


@app.route('/')
def index():
	# Protected route: only logged-in users can access
	if 'user_id' not in session:
		return redirect(url_for('login'))
	return render_template('index.html', result=None)


@app.route('/predict', methods=['POST'])
def predict():
	global model
	# Require login for predictions
	if 'user_id' not in session:
		return redirect(url_for('login'))
	if model is None:
		return "Model not found. Please run train_model.py to generate model.pkl", 500
	try:
		pregnancies = float(request.form.get('pregnancies', 0))
		glucose = float(request.form['glucose'])
		bloodpressure = float(request.form['bloodpressure'])
		skin = float(request.form['skinthickness'])
		insulin = float(request.form['insulin'])
		bmi = float(request.form['bmi'])
		dpf = float(request.form['dpf'])
		age = float(request.form['age'])

		features = np.array([[pregnancies, glucose, bloodpressure, skin, insulin, bmi, dpf, age]])
		pred = model.predict(features)[0]
		result = "Diabetes Detected" if int(pred) == 1 else "No Diabetes"
		return render_template('index.html', result=result)
	except Exception as e:
		return f"Error processing input: {e}", 400


def query_db(query, args=(), one=False):
	conn = sqlite3.connect(DB_PATH)
	conn.row_factory = sqlite3.Row
	cur = conn.execute(query, args)
	rv = cur.fetchall()
	conn.commit()
	conn.close()
	return (rv[0] if rv else None) if one else rv


def login_required(f):
	@wraps(f)
	def decorated_function(*args, **kwargs):
		if 'user_id' not in session:
			return redirect(url_for('login'))
		return f(*args, **kwargs)
	return decorated_function


@app.route('/register', methods=['GET', 'POST'])
def register():
	error = None
	if request.method == 'POST':
		username = request.form.get('username', '').strip()
		password = request.form.get('password', '')
		if not username or not password:
			error = 'Please provide both username and password.'
		else:
			# NOTE: For learning purposes we store plain passwords here.
			# In real applications ALWAYS hash passwords (e.g., with bcrypt).
			try:
				conn = sqlite3.connect(DB_PATH)
				c = conn.cursor()
				c.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
				conn.commit()
				conn.close()
				return redirect(url_for('login'))
			except sqlite3.IntegrityError:
				error = 'Username already exists.'
	return render_template('register.html', error=error)


@app.route('/login', methods=['GET', 'POST'])
def login():
	error = None
	if request.method == 'POST':
		username = request.form.get('username', '').strip()
		password = request.form.get('password', '')
		if not username or not password:
			error = 'Please provide both username and password.'
		else:
			user = query_db('SELECT * FROM users WHERE username = ? AND password = ?', (username, password), one=True)
			if user:
				session['user_id'] = user['id']
				session['username'] = user['username']
				return redirect(url_for('index'))
			else:
				error = 'Invalid credentials.'
	return render_template('login.html', error=error)


@app.route('/logout')
def logout():
	session.clear()
	return redirect(url_for('login'))


@app.route('/info')
def info():
    """Render a separate Field Information page."""
    return render_template('info.html')


if __name__ == '__main__':
	app.run(debug=True)

