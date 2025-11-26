from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "smarthome.db"

# 1. Database Setup (SQLite)
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Table banayenge agar nahi bani hai
    c.execute('''CREATE TABLE IF NOT EXISTS devices 
                 (id INTEGER PRIMARY KEY, name TEXT, status INTEGER)''')
    
    # Default Devices daal dete hain (Agar table khali hai)
    c.execute('SELECT count(*) FROM devices')
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO devices (name, status) VALUES ('Living Room Light', 0)")
        c.execute("INSERT INTO devices (name, status) VALUES ('Bedroom Fan', 0)")
        c.execute("INSERT INTO devices (name, status) VALUES ('Garden Pump', 0)")
        c.execute("INSERT INTO devices (name, status) VALUES ('Door Lock', 0)")
        conn.commit()
        print("Database Initialized with Default Devices.")
    
    conn.close()

# 2. Home Page (Dashboard)
@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM devices")
    devices = c.fetchall()
    conn.close()
    return render_template('index.html', devices=devices)

# 3. Toggle Device (ON/OFF Logic)
@app.route('/toggle/<int:device_id>')
def toggle_device(device_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Current status check karo
    c.execute("SELECT status, name FROM devices WHERE id=?", (device_id,))
    data = c.fetchone()
    current_status = data[0]
    device_name = data[1]
    
    # Status ko palat do (0 hai to 1, 1 hai to 0)
    new_status = 1 if current_status == 0 else 0
    
    c.execute("UPDATE devices SET status=? WHERE id=?", (new_status, device_id))
    conn.commit()
    conn.close()
    
    # Console mein print karo (Simulation)
    state = "ON" if new_status == 1 else "OFF"
    print(f"--- ACTION: {device_name} turned {state} ---")
    
    # Wapas dashboard par bhejo
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db() # App start hone par DB check karega
    print("System Started...")
    app.run(debug=True, port=5001) # Port 5001 use kar rahe hain taaki pichle project se clash na ho