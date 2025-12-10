from flask import Flask, render_template_string, request, redirect, url_for, session
import hashlib
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'секретный-ключ-для-котосайта-123'

# Подключаем модули
from cats_data import CAT_BREEDS, QUESTIONS, STYLE, get_base_html
from auth import load_users, save_users, load_results, save_results, hash_password, register_user, login_user, save_test_result, get_user_results
from routes import setup_routes

# Инициализируем маршруты
setup_routes(app, CAT_BREEDS, QUESTIONS, STYLE, get_base_html)

if __name__ == '__main__':
    print("=" * 60)
    print("🐱 КОТОсайт запущен!")
    print("🌐 Откройте в браузере: http://localhost:5002")
    print("=" * 60)
    
    app.run(debug=True, port=5002, use_reloader=False)