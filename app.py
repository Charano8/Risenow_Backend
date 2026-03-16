from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # Update with your MySQL password
app.config['MYSQL_DB'] = 'risenow'

mysql = MySQL(app)

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    username = data.get('username')

    if not email or not password or not username:
        return jsonify({"error": "Missing required fields"}), 400

    cur = mysql.connection.cursor()

    try:
        # check if email already exists
        cur.execute("SELECT id FROM users WHERE email = %s", (email,))
        existing_user = cur.fetchone()

        if existing_user:
            return jsonify({"error": "Email already registered"}), 409

        hashed_password = generate_password_hash(password)

        # insert user
        cur.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
            (username, email, hashed_password)
        )
        mysql.connection.commit()

        user_id = cur.lastrowid

        return jsonify({
            "message": "User registered successfully",
            "user_id": user_id
        }), 201

    finally:
        cur.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    cur = mysql.connection.cursor()
    cur.execute("SELECT id, username, password_hash, identity, identity_statement, streak, wake_consistency FROM users WHERE email = %s", [email])
    user = cur.fetchone()
    cur.close()

    if user and check_password_hash(user[2], password):
        return jsonify({
            "user_id": user[0],
            "username": user[1],
            "identity": user[3],
            "identity_statement": user[4],
            "streak": user[5],
            "wake_consistency": user[6]
        }), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401

@app.route('/api/sync', methods=['POST'])
def sync_data():
    data = request.json
    user_id = data.get('user_id')
    profile = data.get('profile')  # {identity, identity_statement, streak, wake_consistency}
    alarms = data.get('alarms')    # List of [time, period, label, schedule, is_active, ringtoneName, ringtoneResId]

    if not user_id:
        return jsonify({"error": "User ID required"}), 400

    cur = mysql.connection.cursor()
    try:
        # 1. Sync Profile Data
        if profile:
            cur.execute("""
                UPDATE users SET identity = %s, identity_statement = %s, 
                streak = %s, wake_consistency = %s WHERE id = %s
            """, (profile['identity'], profile['identity_statement'], 
                  profile['streak'], profile['wake_consistency'], user_id))

        # 2. Sync Alarms
        if alarms is not None:
            # Simple sync strategy: Clear and re-insert for consistency
            cur.execute("DELETE FROM alarms WHERE user_id = %s", [user_id])
            for alarm in alarms:
                cur.execute("""
                    INSERT INTO alarms (user_id, alarm_time, period, label, schedule, is_active, ringtone_name, ringtone_res_id)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (user_id, alarm['time'], alarm['period'], alarm['label'], 
                      alarm['schedule'], alarm['is_active'], alarm['ringtoneName'], alarm['ringtoneResId']))
        
        mysql.connection.commit()
        return jsonify({"message": "Sync successful"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cur.close()

@app.route('/forgot-password', methods=['POST'])
def forgot_password():
    import random
    from datetime import datetime, timedelta
    
    data = request.json
    email = data.get('email')
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT id FROM users WHERE email = %s", [email])
    user = cur.fetchone()
    
    if user:
        otp = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        expiry = datetime.now() + timedelta(minutes=10)
        
        cur.execute("UPDATE users SET otp = %s, otp_expiry = %s WHERE id = %s", 
                    (otp, expiry, user[0]))
        mysql.connection.commit()
        cur.close()

        send_otp_email(email, otp)

        return jsonify({"message": "OTP sent to email"}), 200
    else:
        cur.close()
        return jsonify({"error": "Email not found"}), 404
import smtplib
from email.mime.text import MIMEText

def send_otp_email(receiver_email, otp):
    sender_email = "charandevalapalli@gmail.com"
    app_password = "desmkxcqwnzckreq"

    subject = "Your OTP for Password Reset"
    body = f"Your OTP is: {otp}\nThis OTP will expire in 10 minutes."

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, app_password)
    server.sendmail(sender_email, receiver_email, msg.as_string())
    server.quit()

@app.route('/api/verify-otp', methods=['POST'])
def verify_otp():
    from datetime import datetime
    
    data = request.json
    email = data.get('email')
    otp = data.get('otp')
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT otp, otp_expiry FROM users WHERE email = %s", [email])
    res = cur.fetchone()
    cur.close()
    
    if res and res[0] == otp:
        if datetime.now() < res[1]:
            return jsonify({"message": "OTP verified"}), 200
        else:
            return jsonify({"error": "OTP expired"}), 400
    else:
        return jsonify({"error": "Invalid OTP"}), 400

@app.route('/api/reset-password', methods=['POST'])
def reset_password():
    from datetime import datetime
    
    data = request.json
    email = data.get('email')
    otp = data.get('otp')
    new_password = data.get('new_password')
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT otp, otp_expiry FROM users WHERE email = %s", [email])
    res = cur.fetchone()
    
    if res and res[0] == otp and datetime.now() < res[1]:
        hashed_password = generate_password_hash(new_password)
        cur.execute("UPDATE users SET password_hash = %s, otp = NULL, otp_expiry = NULL WHERE email = %s", 
                    (hashed_password, email))
        mysql.connection.commit()
        cur.close()
        return jsonify({"message": "Password reset successful"}), 200
    else:
        cur.close()
        return jsonify({"error": "Invalid or expired OTP"}), 400
    # ------------------- ALARM APIs -------------------

@app.route('/api/add_alarm', methods=['POST'])
def add_alarm():
    data = request.json

    user_id = data.get('user_id')
    alarm_time = data.get('alarm_time')
    period = data.get('period')
    label = data.get('label')
    schedule = data.get('schedule')
    is_active = data.get('is_active')
    ringtone_name = data.get('ringtone_name')
    ringtone_res_id = data.get('ringtone_res_id')

    cur = mysql.connection.cursor()

    cur.execute("""
        INSERT INTO alarms 
        (user_id, alarm_time, period, label, schedule, is_active, ringtone_name, ringtone_res_id)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        user_id,
        alarm_time,
        period,
        label,
        schedule,
        is_active,
        ringtone_name,
        ringtone_res_id
    ))

    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Alarm added successfully"}), 201


@app.route('/api/get_alarms/<int:user_id>', methods=['GET'])
def get_alarms(user_id):

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM alarms WHERE user_id = %s", [user_id])

    alarms = cur.fetchall()

    result = []

    for alarm in alarms:
        result.append({
            "id": alarm[0],
            "user_id": alarm[1],
            "alarm_time": alarm[2],
            "period": alarm[3],
            "label": alarm[4],
            "schedule": alarm[5],
            "is_active": alarm[6],
            "ringtone_name": alarm[7],
            "ringtone_res_id": alarm[8]
        })

    cur.close()

    return jsonify(result), 200
@app.route('/api/update_streak', methods=['POST'])
def update_streak():

    data = request.json
    user_id = data.get('user_id')
    streak = data.get('streak')
    wake_consistency = data.get('wake_consistency')

    cur = mysql.connection.cursor()

    cur.execute("""
        UPDATE users
        SET streak = %s, wake_consistency = %s
        WHERE id = %s
    """, (streak, wake_consistency, user_id))

    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Streak updated successfully"}), 200
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)