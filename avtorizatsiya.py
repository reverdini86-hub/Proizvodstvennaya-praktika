import hashlib
import json
import os
from datetime import datetime

USERS_FILE = 'users.json'
RESULTS_FILE = 'test_results.json'

def load_users():
    """Загружает пользователей из файла"""
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_users(users):
    """Сохраняет пользователей в файл"""
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def load_results():
    """Загружает результаты тестов"""
    if os.path.exists(RESULTS_FILE):
        try:
            with open(RESULTS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_results(results):
    """Сохраняет результаты тестов"""
    with open(RESULTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

def hash_password(password):
    """Хеширует пароль"""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, login, password):
    """Регистрирует нового пользователя"""
    users = load_users()
    
    # Проверяем, не занят ли логин
    if login in users:
        return False, "Этот логин уже занят!"
    
    # Создаем нового пользователя
    users[login] = {
        'username': username,
        'login': login,
        'password_hash': hash_password(password),
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'last_login': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'total_tests': 0,
        'best_score': 0
    }
    
    save_users(users)
    return True, "Регистрация успешна!"

def login_user(login, password):
    """Авторизует пользователя"""
    users = load_users()
    
    if login not in users:
        return False, "Пользователь не найден!"
    
    user = users[login]
    
    if user['password_hash'] != hash_password(password):
        return False, "Неверный пароль!"
    
    # Обновляем время последнего входа
    user['last_login'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_users(users)
    
    return True, user

def save_test_result(user_login, score, total, wrong_answers):
    """Сохраняет результат теста"""
    results = load_results()
    
    if user_login not in results:
        results[user_login] = []
    
    test_result = {
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'score': score,
        'total': total,
        'percent': int((score / total) * 100),
        'wrong_answers': wrong_answers
    }
    
    results[user_login].append(test_result)
    save_results(results)
    
    # Обновляем статистику пользователя
    users = load_users()
    if user_login in users:
        users[user_login]['total_tests'] += 1
        if score > users[user_login]['best_score']:
            users[user_login]['best_score'] = score
        save_users(users)

def get_user_results(user_login):
    """Получает результаты тестов пользователя"""
    results = load_results()
    return results.get(user_login, [])