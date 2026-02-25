from flask import Flask, render_template, request, redirect, url_for
import oracledb
import config

app = Flask(__name__)

def get_connection():
    return oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        dsn=config.DB_DSN
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/passenger')
def passenger():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Passenger")
    passengers = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('passenger.html', passengers=passengers)

@app.route('/airport_staff')
def airport_staff():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Security")
    security = cursor.fetchall()
    cursor.execute("SELECT * FROM TrafficControl")
    traffic = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('airport_staff.html', security=security, traffic=traffic)

@app.route('/airline_staff')
def airline_staff():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Pilot")
    pilots = cursor.fetchall()
    cursor.execute("SELECT * FROM Flight")
    flights = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('airline_staff.html', pilots=pilots, flights=flights)

if __name__ == '__main__':
    app.run(debug=True)
