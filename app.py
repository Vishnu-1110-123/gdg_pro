from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "registrations.json"

# Ensure file exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

def load_registrations():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_registration(registration):
    registrations = load_registrations()
    registrations.append(registration)
    with open(DATA_FILE, "w") as f:
        json.dump(registrations, f, indent=4)

@app.route('/')
def home():
    registrations = load_registrations()
    return render_template('index.html', registrations=registrations)

@app.route('/register', methods=['POST'])
def register():
    name = request.form.get('name')
    email = request.form.get('email')
    event = request.form.get('event')

    if not name or not email or not event:
        return "All fields are required!", 400

    save_registration({
        "name": name,
        "email": email,
        "event": event
    })

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
