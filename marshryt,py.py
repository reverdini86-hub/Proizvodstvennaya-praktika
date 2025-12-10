from flask import render_template_string, request, redirect, url_for, session
from datetime import datetime

def get_register_form(username="", login=""):
    """Возвращает HTML форму регистрации"""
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
        
        <button type="submit" class="btn btn-success" style="margin-top: 10px;">
            <i class="fas fa-user-plus"></i> Зарегистрироваться
        </button>
    </form>
    '''

def get_login_form(login=""):
    """Возвращает HTML форму входа"""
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
        
        <button type="submit" class="btn btn-primary" style="margin-top: 10px;">
            <i class="fas fa-sign-in-alt"></i> Войти
        </button>
    </form>
    '''

def setup_routes(app, CAT_BREEDS, QUESTIONS, STYLE, get_base_html):
    from auth import load_users, save_users, load_results, save_results, hash_password, register_user, login_user, save_test_result, get_user_results
    
    @app.route('/')
    def index():
        """Главная страница"""
        user = session.get('user')
        
        cats_html = '''
        <div style="text-align: center; margin-bottom: 30px;">
            <h2 style="color: #4b0082;"><i class="fas fa-star"></i> Изучайте породы кошек</h2>
            <p style="font-size: 1.1rem; color: #666;">Ознакомьтесь с информацией на сайте, чтобы узнать больше о вашей любимой породы кошки</p>
        </div>
        <div class="cat-grid">
        '''
        
        for cat in CAT_BREEDS:
            cats_html += f'''
            <div class="cat-card">
                <img src="{cat['image']}" alt="{cat['name']}" class="cat-image">
                <div class="cat-info">
                    <h3 class="cat-name">
                        <i class="fas fa-cat"></i> {cat['name']}
                    </h3>
                    <p class="cat-description">{cat['description']}</p>
                    <div class="cat-fact">
                        <i class="fas fa-lightbulb"></i> <strong>Интересный факт:</strong> {cat['fact']}
                    </div>
                </div>
            </div>
            '''
        
        cats_html += '''
        </div>
        
        <div style="text-align: center; margin: 40px 0;">
        '''
        
        if user:
            cats_html += '''
            <a href="/test" class="btn btn-success" style="padding: 15px 40px; font-size: 1.2rem;">
                <i class="fas fa-play-circle"></i> Начать тест о кошках
            </a>
            '''
        else:
            cats_html += '''
            <div class="auth-container">
                <h3 style="color: #4b0082; text-align: center;">🔐 Зарегистрируйтесь, чтобы сохранять результаты!</h3>
                <p style="text-align: center; margin: 20px 0;">Только зарегистрированные пользователи могут сохранять результаты тестов и отслеживать прогресс.</p>
                <div style="display: flex; gap: 15px; justify-content: center;">
                    <a href="/register" class="btn btn-success">Зарегистрироваться</a>
                    <a href="/login" class="btn btn-primary">Войти</a>
                </div>
            </div>
            '''
        
        cats_html += '''
            <p style="margin-top: 15px; color: #666;">Проверьте свои знания после изучения пород!</p>
        </div>
        '''
        
        return get_base_html(cats_html, user)
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """Страница регистрации"""
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            login = request.form.get('login', '').strip()
            password = request.form.get('password', '')
            confirm_password = request.form.get('confirm_password', '')
            
            # Валидация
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
            
            # Регистрация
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
        
        # GET запрос - показываем форму
        register_html = '''
        <div class="auth-container">
            <h2 style="color: #4b0082; text-align: center;">📝 Регистрация</h2>
            <p style="text-align: center; margin-bottom: 20px; color: #666;">Создайте аккаунт, чтобы сохранять результаты тестов</p>
        '''
        register_html += get_register_form()
        register_html += '''
            <div class="auth-links">
                <p>Уже есть аккаунт? <a href="/login">Войдите</a></p>
            </div>
        </div>
        '''
        
        return get_base_html(register_html)
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Страница входа"""
        if request.method == 'POST':
            login = request.form.get('login', '').strip()
            password = request.form.get('password', '')
            
            if not login or not password:
                error_html = '''
                <div class="auth-container">
                    <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
                    <div class="form-error">
                        <i class="fas fa-exclamation-circle"></i> Заполните все поля!
                    </div>
                '''
                error_html += get_login_form(login)
                return get_base_html(error_html)
            
            # Авторизация
            success, result = login_user(login, password)
            
            if success:
                # Сохраняем пользователя в сессии
                session['user'] = result
                session['user_login'] = login
                
                success_html = f'''
                <div class="auth-container">
                    <h2 style="color: #4b0082; text-align: center;">🔑 Вход в аккаунт</h2>
                    <div class="form-success">
                        <i class="fas fa-check-circle"></i> Вход выполнен успешно! Привет, {result['username']}!
                    </div>
                    <div style="text-align: center; margin-top: 20px;">
                        <a href="/" class="btn btn-primary">На главную</a>
                        <a href="/test" class="btn btn-success">Пройти тест</a>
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
                error_html += get_login_form(login)
                return get_base_html(error_html)
        
        # GET запрос - показываем форму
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
    
    @app.route('/logout')
    def logout():
        """Выход из аккаунта"""
        session.pop('user', None)
        session.pop('user_login', None)
        return redirect('/')
    
    @app.route('/profile')
    def profile():
        """Страница профиля пользователя"""
        user = session.get('user')
        if not user:
            return redirect('/login')
        
        # Получаем результаты тестов
        results = get_user_results(session.get('user_login', ''))
        
        profile_html = f'''
        <div class="test-container">
            <h2 style="color: #4b0082;"><i class="fas fa-user"></i> Мой профиль</h2>
            
            <div style="background: #f0e6ff; padding: 20px; border-radius: 10px; margin: 20px 0;">
                <h3>👤 Информация</h3>
                <p><strong>Имя:</strong> {user['username']}</p>
                <p><strong>Логин:</strong> {user['login']}</p>
                <p><strong>Дата регистрации:</strong> {user['created_at']}</p>
                <p><strong>Последний вход:</strong> {user['last_login']}</p>
                <p><strong>Всего тестов:</strong> {user['total_tests']}</p>
                <p><strong>Лучший результат:</strong> {user['best_score']}/10</p>
            </div>
            
            <h3 style="color: #4b0082; margin-top: 30px;">📊 История тестов</h3>
        '''
        
        if results:
            for result in reversed(results):  # Показываем новые сначала
                profile_html += f'''
                <div style="background: #f8f5ff; padding: 15px; margin: 10px 0; border-radius: 10px; border-left: 4px solid #9370db;">
                    <div style="color: #666; font-size: 0.9rem;">{result['date']}</div>
                    <div>Результат: <span style="font-weight: bold; color: #4b0082;">{result['score']}/{result['total']}</span> ({result['percent']}%)</div>
                </div>
                '''
        else:
            profile_html += '''
            <div style="text-align: center; padding: 30px; color: #666;">
                <p style="font-size: 1.2rem;">📝 Вы ещё не проходили тесты!</p>
                <a href="/test" class="btn btn-success" style="margin-top: 15px;">Пройти первый тест</a>
            </div>
            '''
        
        profile_html += '''
            <div style="text-align: center; margin-top: 30px;">
                <a href="/test" class="btn btn-success">Пройти ещё тест</a>
                <a href="/" class="btn btn-primary">На главную</a>
            </div>
        </div>
        '''
        
        return get_base_html(profile_html, user)
    
    @app.route('/test', methods=['GET', 'POST'])
    def test():
        """Страница теста"""
        user = session.get('user')
        
        if request.method == 'POST':
            # Проверяем ответы
            score = 0
            total = len(QUESTIONS)
            wrong_answers = []
            
            for question in QUESTIONS:
                answer_key = f'q{question["id"]}'
                user_answer = request.form.get(answer_key, '')
                
                if user_answer and int(user_answer) == question['correct']:
                    score += 1
                else:
                    user_choice = 'Нет ответа'
                    if user_answer:
                        idx = int(user_answer)
                        if 0 <= idx < len(question['options']):
                            user_choice = question['options'][idx]
                    
                    correct_choice = question['options'][question['correct']]
                    wrong_answers.append({
                        'question': question['text'],
                        'user_answer': user_choice,
                        'correct_answer': correct_choice
                    })
            
            percent = int((score / total) * 100)
            
            # Сохраняем результат если пользователь авторизован
            if user:
                save_test_result(session['user_login'], score, total, wrong_answers)
            
            # HTML результатов
            results_html = f'''
            <div class="result-box">
                <h2><i class="fas fa-trophy"></i> Результаты теста</h2>
                
                <div class="score">{score}/{total}</div>
            '''
            
            if score == total:
                results_html += '''
                <p class="feedback">
                    <span class="cat-emoji">🏆</span>
                    Идеально! Вы настоящий эксперт по кошкам! 
                    <span class="cat-emoji">🎉</span>
                </p>
                <p>Все кошки мира горды вами!</p>
                '''
            elif score >= total * 0.7:
                results_html += '''
                <p class="feedback">
                    <span class="cat-emoji">😻</span>
                    Отлично! Вы прекрасно знаете кошачьи породы!
                </p>
                <p>Вы заслужили почётное звание "Котофея"!</p>
                '''
            elif score >= total * 0.5:
                results_html += '''
                <p class="feedback">
                    <span class="cat-emoji">😸</span>
                    Хорошо! Вы знаете кошек, но есть куда расти!
                </p>
                <p>Продолжайте изучать наших пушистых друзей!</p>
                '''
            else:
                results_html += '''
                <p class="feedback">
                    <span class="cat-emoji">😿</span>
                    Ещё есть что изучить о кошках!
                </p>
                <p>Вернитесь к изучению пород и попробуйте снова!</p>
                '''
            
            results_html += f'''
                <div style="margin: 30px 0;">
                    <p>Правильных ответов: <span class="highlight">{score} из {total}</span></p>
                    <p>Процент правильных: <span class="highlight">{percent}%</span></p>
                </div>
            '''
            
            if user:
                results_html += f'''
                <div style="background: rgba(255, 255, 255, 0.2); padding: 15px; border-radius: 10px; margin: 20px 0;">
                    <p><i class="fas fa-save"></i> Результат сохранён в вашем профиле!</p>
                    <p>Всего тестов: {user['total_tests']} | Лучший результат: {user['best_score']}/10</p>
                </div>
                '''
            else:
                results_html += '''
                <div style="background: rgba(255, 255, 255, 0.2); padding: 15px; border-radius: 10px; margin: 20px 0;">
                    <p><i class="fas fa-exclamation-circle"></i> Результат не сохранён! Зарегистрируйтесь, чтобы сохранять результаты.</p>
                    <a href="/register" class="btn btn-warning" style="margin-top: 10px;">Зарегистрироваться</a>
                </div>
                '''
            
            results_html += '''
                <div style="display: flex; gap: 15px; justify-content: center;">
                    <a href="/" class="btn btn-primary">
                        <i class="fas fa-home"></i> К породам кошек
                    </a>
                    <a href="/test" class="btn btn-secondary">
                        <i class="fas fa-redo"></i> Пройти тест снова
                    </a>
            '''
            
            if user:
                results_html += '''
                    <a href="/profile" class="btn btn-warning">
                        <i class="fas fa-user"></i> Мой профиль
                    </a>
                '''
            
            results_html += '''
                </div>
            </div>
            '''
            
            if wrong_answers:
                results_html += '''
                <div class="test-container" style="margin-top: 30px;">
                    <h3 style="color: #4b0082; margin-bottom: 20px;">
                        <i class="fas fa-lightbulb"></i> Что стоит повторить:
                    </h3>
                '''
                
                for wrong in wrong_answers:
                    results_html += f'''
                    <div class="question-card">
                        <p><strong>Вопрос:</strong> {wrong['question']}</p>
                        <p style="color: #dc3545;"><strong>Ваш ответ:</strong> {wrong['user_answer']}</p>
                        <p style="color: #28a745;"><strong>Правильный ответ:</strong> {wrong['correct_answer']}</p>
                    </div>
                    '''
                
                results_html += '</div>'
            
            return get_base_html(results_html, user)
        
        # GET запрос - показываем тест
        test_html = '''
        <div class="test-container">
            <h2 style="color: #4b0082; margin-bottom: 10px;">
                <i class="fas fa-graduation-cap"></i> Тест: Насколько хорошо вы знаете кошек?
            </h2>
        '''
        
        if user:
            test_html += f'''
            <p style="color: #666; margin-bottom: 20px;">
                Ответьте на 10 вопросов о породах кошек. Результаты будут сохранены в вашем профиле.
            </p>
            <div style="background: #f0e6ff; padding: 15px; border-radius: 10px; margin-bottom: 20px;">
                <p><strong>👤 Вы вошли как:</strong> {user['username']}</p>
                <p><strong>📊 Ваша статистика:</strong> Тестов: {user['total_tests']} | Лучший: {user['best_score']}/10</p>
            </div>
            '''
        else:
            test_html += '''
            <p style="color: #666; margin-bottom: 20px;">
                Ответьте на 10 вопросов о породах кошек. 
                <span style="color: #ff69b4; font-weight: bold;">Для сохранения результатов зарегистрируйтесь!</span>
            </p>
            <div style="background: #ffe6f0; padding: 15px; border-radius: 10px; margin-bottom: 20px; border-left: 4px solid #ff69b4;">
                <p><i class="fas fa-info-circle"></i> Вы проходите тест как гость. Результаты не будут сохранены.</p>
                <a href="/register" class="btn btn-warning" style="margin-top: 10px;">Зарегистрироваться</a>
                <a href="/login" class="btn btn-primary" style="margin-top: 10px;">Войти</a>
            </div>
            '''
        
        test_html += '''
            <div class="progress-bar">
                <div class="progress" id="progress"></div>
            </div>
            
            <form method="POST" action="/test">
        '''
        
        for question in QUESTIONS:
            test_html += f'''
            <div class="question-card">
                <h3 style="margin-bottom: 15px;">Вопрос {question['id']}: {question['text']}</h3>
                <div class="options">
            '''
            
            letters = ['A', 'B', 'C', 'D']
            for i, option in enumerate(question['options']):
                test_html += f'''
                    <label class="option">
                        <input type="radio" name="q{question['id']}" value="{i}" required>
                        {letters[i]}) {option}
                    </label>
                '''
            
            test_html += '''
                </div>
            </div>
            '''
        
        test_html += '''
                <div style="text-align: center; margin-top: 30px;">
                    <button type="submit" class="btn btn-primary" style="padding: 15px 50px; font-size: 1.2rem;">
                        <i class="fas fa-paper-plane"></i> Проверить ответы
                    </button>
                </div>
            </form>
        </div>
        
        <script>
        document.addEventListener('DOMContentLoaded', function() {
            const options = document.querySelectorAll('.option');
            options.forEach(option => {
                option.addEventListener('click', function() {
                    // Снимаем выделение со всех вариантов в этой группе
                    const radio = this.querySelector('input[type="radio"]');
                    const name = radio.name;
                    document.querySelectorAll(`input[name="${name}"]`).forEach(input => {
                        input.parentElement.classList.remove('selected');
                    });
                    // Выделяем выбранный вариант
                    this.classList.add('selected');
                    radio.checked = true;
                });
            });
        });
        </script>
        '''
        
        return get_base_html(test_html, user)
    
    @app.route('/stats')
    def stats():
        """Страница статистики"""
        user = session.get('user')
        
        stats_html = f'''
        <div class="test-container">
            <h2 style="color: #4b0082;"><i class="fas fa-chart-bar"></i> Кошачья статистика</h2>
            <p style="margin: 20px 0;">На сайте представлено <span class="highlight">{len(CAT_BREEDS)}</span> пород кошек!</p>
            
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin: 30px 0;">
                <div style="background: #f0e6ff; padding: 20px; border-radius: 10px;">
                    <h4><i class="fas fa-award"></i> Самая ласковая</h4>
                    <p style="font-size: 1.2rem; color: #8a2be2;">Регдолл</p>
                </div>
                <div style="background: #f0e6ff; padding: 20px; border-radius: 10px;">
                    <h4><i class="fas fa-weight"></i> Самая крупная</h4>
                    <p style="font-size: 1.2rem; color: #8a2be2;">Мейн-кун</p>
                </div>
                <div style="background: #f0e6ff; padding: 20px; border-radius: 10px;">
                    <h4><i class="fas fa-volume-up"></i> Самая разговорчивая</h4>
                    <p style="font-size: 1.2rem; color: #8a2be2;">Сиамская</p>
                </div>
                <div style="background: #f0e6ff; padding: 20px; border-radius: 10px;">
                    <h4><i class="fas fa-water"></i> Любит воду</h4>
                    <p style="font-size: 1.2rem; color: #8a2be2;">Бенгальская</p>
                </div>
            </div>
            
            <a href="/" class="btn btn-primary">
                <i class="fas fa-arrow-left"></i> Назад к породам
            </a>
        </div>
        '''
        
        return get_base_html(stats_html, user)