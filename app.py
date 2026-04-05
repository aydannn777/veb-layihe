from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# 1. Ana səhifəni (Login) göstər
@app.route('/')
def home():
    return render_template('login.html')

# 2. Dashboard səhifəsini göstər
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# 3. Giriş məlumatlarını yoxlayan hissə
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Bazada yoxlayırıq
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"status": "success"}) # Tapıldısa
    else:
        return jsonify({"status": "error", "message": "İstifadəçi adı və ya şifrə yanlışdır!"}) # Tapılmadısa

# BU HİSSƏ ÇOX VACİBDİR: Proqramı işlədən budur!
if __name__ == '__main__':
    print("Server başladılır... http://127.0.0.1:5000 ünvanına daxil olun.")
    app.run(debug=True)