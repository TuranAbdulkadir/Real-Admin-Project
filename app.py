from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "cok_gizli_anahtar"  # Güvenlik için gerekli rastgele bir yazı

# Sahte Veritabanı (Şimdilik kullanıcı adı ve şifre burada)
USERS = {
    "admin": "12345"
}

# 1. ANA SAYFA
@app.route('/')
def home():
    return render_template('index.html')

# 2. GİRİŞ YAPMA SAYFASI
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Kullanıcı adı ve şifre doğru mu?
        if username in USERS and USERS[username] == password:
            session['user'] = username  # Oturumu başlat
            return redirect(url_for('dashboard'))
        else:
            return "Hatalı Şifre! Geri dönüp tekrar dene."
            
    return render_template('login.html')

# 3. ADMIN PANELİ (KORUMALI ALAN) 🔒
@app.route('/dashboard')
def dashboard():
    if 'user' in session:  # Eğer giriş yapılmışsa
        return render_template('dashboard.html', user=session['user'])
    else:
        return redirect(url_for('login'))  # Giriş yoksa login'e at

# 4. ÇIKIŞ YAP
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)