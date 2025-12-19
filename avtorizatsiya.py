from flask import Flask, render_template_string, request, redirect, url_for, session
import hashlib
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'секретный-ключ-для-котосайта-123'

STYLE = '''
<style>
    * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background: linear-gradient(135deg, #f5f0ff 0%, #e6e0ff 100%); color: #333; min-height: 100vh; padding: 20px; }
    .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
    header { background: linear-gradient(to right, #8a2be2, #4b0082); color: white; padding: 25px; border-radius: 15px; margin-bottom: 30px; box-shadow: 0 5px 15px rgba(139, 0, 139, 0.3); text-align: center; }
    h1 { font-size: 2.8rem; margin-bottom: 10px; text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3); }
    .tagline { font-size: 1.2rem; opacity: 0.9; margin-bottom: 20px; }
    .nav-buttons { display: flex; gap: 15px; justify-content: center; margin-top: 20px; }
    .btn { padding: 12px 25px; border: none; border-radius: 25px; font-size: 1rem; cursor: pointer; transition: all 0.3s ease; text-decoration: none; display: inline-block; text-align: center; }
    .btn-primary { background: #9370db; color: white; }
    .btn-primary:hover { background: #8a2be2; transform: translateY(-2px); box-shadow: 0 5px 10px rgba(138, 43, 226, 0.4); }
    .btn-warning { background: #ff69b4; color: white; }
    .btn-warning:hover { background: #ff1493; }
    .auth-container { background: white; border-radius: 15px; padding: 30px; margin: 30px auto; max-width: 500px; box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1); }
    .auth-form { display: flex; flex-direction: column; gap: 20px; }
    .form-group { display: flex; flex-direction: column; gap: 8px; }
    .form-label { color: #4b0082; font-weight: bold; }
    .form-input { padding: 12px 15px; border: 2px solid #e6e0ff; border-radius: 10px; font-size: 1rem; transition: all 0.3s ease; }
    .form-input:focus { outline: none; border-color: #9370db; box-shadow: 0 0 0 3px rgba(147, 112, 219, 0.2); }
    .form-error { color: #dc3545; background: #ffe6e6; padding: 10px; border-radius: 8px; border-left: 4px solid #dc3545; margin: 10px 0; }
    .form-success { color: #28a745; background: #e6ffe6; padding: 10px; border-radius: 8px; border-left: 4px solid #28a745; margin: 10px 0; }
    .auth-links { text-align: center; margin-top: 20px; padding-top: 20px; border-top: 2px solid #e6e0ff; }
    .user-info { background: rgba(255, 255, 255, 0.2); padding: 10px 20px; border-radius: 20px; margin-bottom: 15px; display: inline-block; }
    footer { text-align: center; margin-top: 40px; padding: 20px; color: #666; border-top: 2px solid #e6e0ff; }
    @media (max-width: 768px) { h1 { font-size: 2rem; } .nav-buttons { flex-direction: column; align-items: center; } .btn { width: 100%; max-width: 300px; } }
</style>
'''

USERS_FILE = 'users.json'

def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_users(users):
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, login, password):
    users = load_users()
    
    if login in users:
        return False, "Этот логин уже занят!"
    
    users[login] = {
        'username': username,
        'login': login,
        'password_hash': hash_password(password),
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'last_login': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    save_users(users)
    return True, "Регистрация успешна!"

def login_user(login, password):
    users = load_users()
    
    if login not in users:
        return False, "Пользователь не найден!"
    
    user = users[login]
    
    if user['password_hash'] != hash_password(password):
        return False, "Неверный пароль!"
    
    user['last_login'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_users(users)
    
    return True, user

def get_base_html(content="", user=None):
    user_info = ""
    nav_buttons = ""
    
    if user:
        user_info = f'''
        <div class="user-info">
            👋 Привет, <strong>{user['username']}</strong>!
            <a href="/logout" style="color: #fff; background: #ff69b4; padding: 5px 10px; border-radius: 10px; margin-left: 10px; text-decoration: none;">Выйти</a>
        </div>
        '''
        
        nav_buttons = f'''
        <div class="nav-buttons">
            <a href="/" class="btn btn-primary">
                <i class="fas fa-home"></i> Главная
            </a>
        </div>
        '''
    else:
        nav_buttons = f'''
        <div class="nav-buttons">
            <a href="/" class="btn btn-primary">
                <i class="fas fa-home"></i> Главная
            </a>
            <a href="/register" class="btn btn-warning">
                <i class="fas fa-user-plus"></i> Регистрация
            </a>
            <a href="/login" class="btn btn-warning">
                <i class="fas fa-sign-in-alt"></i> Вход
            </a>
        </div>
        '''
    
    return f'''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🐱 КОТОсайт - Регистрация и вход</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    {STYLE}
</head>
<body>
    <div class="container">
        <header>
            <h1><i class="fas fa-paw"></i> КОТОсайт</h1>
            <p class="tagline">Система регистрации и входа</p>
            {user_info}
            {nav_buttons}
        </header>
        {content}
        <footer>
            <p>Модуль 2: Только регистрация и вход</p>
        </footer>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    user = session.get('user')
    
    if user:
        content = f'''
        <div class="auth-container">
            <h2 style="color: #4b0082; text-align: center;">✅ Вы вошли в систему</h2>
            <p style="text-align: center;">Добро пожаловать, <strong>{user['username']}</strong>!</p>
            <p style="text-align: center;">Ваш логин: <strong>{user['login']}</strong></p>
            <p style="text-align: center;">Дата регистрации: {user['created_at']}</p>
            <div style="text-align: center; margin-top: 20px;">
                <a href="/logout" class="btn btn-warning">Выйти</a>
            </div>
        </div>
        '''
    else:
        content = '''
        <div class="auth-container">
            <h2 style="color: #4b0082; text-align: center;">🔐 Система авторизации</h2>
            <p style="text-align: center; margin: 20px 0;">Для использования системы войдите или зарегистрируйтесь</p>
            <div style="display: flex; gap: 15px; justify-content: center;">
                <a href="/register" class="btn btn-warning">Регистрация</a>
                <a href="/login" class="btn btn-warning">Вход</a>
            </div>
        </div>
        '''
    
    return get_base_html(content, user)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        login = request.form.get('login', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if not username or not login or not password:
            error_html = '''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> Все поля обязательны для заполнения!
                </div>
            '''
            error_html += get_register_form(username, login)
            return get_base_html(error_html)
        
        if password != confirm_password:
            error_html = '''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> Пароли не совпадают!
                </div>
            '''
            error_html += get_register_form(username, login)
            return get_base_html(error_html)
        
        if len(password) < 4:
            error_html = '''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> Пароль должен быть не менее 4 символов!
                </div>
            '''
            error_html += get_register_form(username, login)
            return get_base_html(error_html)
        
        success, message = register_user(username, login, password)
        
        if success:
            success_html = f'''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
                <div class="form-success">
                    <i class="fas fa-check-circle"></i> {message}
                </div>
                <div style="text-align: center; margin-top: 20px;">
                    <a href="/login" class="btn btn-primary">Войти в аккаунт</a>
                </div>
            </div>
            '''
            return get_base_html(success_html)
        else:
            error_html = f'''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> {message}
                </div>
            '''
            error_html += get_register_form(username, login)
            return get_base_html(error_html)
    
    register_html = '''
    <div class="auth-container">
        <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
        <p style="text-align: center; margin-bottom: 20px; color: #666;">Создайте аккаунт</p>
    '''
    register_html += get_register_form()
    register_html += '''
        <div class="auth-links">
            <p>Уже есть аккаунт? <a href="/login">Войдите</a></p>
        </div>
    </div>
    '''
    
    return get_base_html(register_html)

def get_register_form(username="", login=""):
    return f'''
    <form method="POST" class="auth-form">
        <div class="form-group">
            <label class="form-label">Ваше имя:</label>
            <input type="text" name="username" class="form-input" value="{username}" required placeholder="Иван Иванов">
        </div>
        
        <div class="form-group">
            <label class="form-label">Логин:</label>
            <input type="text" name="login" class="form-input" value="{login}" required placeholder="ivan123">
        </div>
        
        <div class="form-group">
            <label class="form-label">Пароль:</label>
            <input type="password" name="password" class="form-input" required placeholder="Минимум 4 символа">
        </div>
        
        <div class="form-group">
            <label class="form-label">Подтвердите пароль:</label>
            <input type="password" name="confirm_password" class="form-input" required placeholder="Повторите пароль">
        </div>
        
        <button type="submit" class="btn btn-warning" style="margin-top: 10px;">
            <i class="fas fa-user-plus"></i> Зарегистрироваться
        </button>
    </form>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_input = request.form.get('login', '').strip()
        password = request.form.get('password', '')
        
        if not login_input or not password:
            error_html = '''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> Заполните все поля!
                </div>
            '''
            error_html += get_login_form(login_input)
            return get_base_html(error_html)
        
        success, result = login_user(login_input, password)
        
        if success:
            session['user'] = result
            session['user_login'] = login_input
            
            success_html = f'''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
                <div class="form-success">
                    <i class="fas fa-check-circle"></i> Вход выполнен успешно! Привет, {result['username']}!
                </div>
                <div style="text-align: center; margin-top: 20px;">
                    <a href="/" class="btn btn-primary">На главную</a>
                </div>
            </div>
            '''
            return get_base_html(success_html, result)
        else:
            error_html = f'''
            <div class="auth-container">
                <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
                <div class="form-error">
                    <i class="fas fa-exclamation-circle"></i> {result}
                </div>
            '''
            error_html += get_login_form(login_input)
            return get_base_html(error_html)
    
    login_html = '''
    <div class="auth-container">
        <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
        <p style="text-align: center; margin-bottom: 20px; color: #666;">Войдите, чтобы продолжить</p>
    '''
    login_html += get_login_form()
    login_html += '''
        <div class="auth-links">
            <p>Нет аккаунта? <a href="/register">Зарегистрируйтесь</a></p>
        </div>
    </div>
    '''
    
    return get_base_html(login_html)

def get_login_form(login=""):
    return f'''
    <form method="POST" class="auth-form">
        <div class="form-group">
            <label class="form-label">Логин:</label>
            <input type="text" name="login" class="form-input" value="{login}" required placeholder="Ваш логин">
        </div>
        
        <div class="form-group">
            <label class="form-label">Пароль:</label>
            <input type="password" name="password" class="form-input" required placeholder="Ваш пароль">
        </div>
        
        <button type="submit" class="btn btn-warning" style="margin-top: 10px;">
            <i class="fas fa-sign-in-alt"></i> Войти
        </button>
    </form>
    '''

@app.route('/logout')
def logout():
    session.pop('user', None)
    session.pop('user_login', None)
    return redirect('/')

if __name__ == '__main__':
    print("=" * 60)
    print("🐱 МОДУЛЬ 2: РЕГИСТРАЦИЯ И ВХОД")
    print("🌐 Запущен на: http://localhost:5002")
    print("=" * 60)
    print("👤 Функции:")
    print("• Регистрация новых пользователей")
    print("• Вход по логину и паролю")
    print("• Хранение данных в users.json")
    print("• Защита паролей (хеширование)")
    print("=" * 60)
    print("🚀 Для запуска: python cats_auth.py")
    print("=" * 60)
    app.run(debug=True, port=5002, use_reloader=False)