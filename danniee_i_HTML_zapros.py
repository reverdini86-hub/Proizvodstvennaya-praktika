# Данные о породах кошек
CAT_BREEDS = [
    {
        'id': 1,
        'name': 'Регдолл',
        'image': '/static/cats/1.jpg',
        'description': 'Порода известна своей флегматичностью и спокойным характером. Название переводится как "тряпичная кукла" - когда берёшь на руки, они полностью расслабляются.',
        'fact': 'Самая ласковая и спокойная порода кошек в мире!'
    },
    {
        'id': 2,
        'name': 'Мейн-кун',
        'image': '/static/cats/2.jpg',
        'description': 'Крупнейшая домашняя порода кошек. Дружелюбные, умные и игривые, часто описываются как "нежные гиганты".',
        'fact': 'Могут весить до 15 кг и имеют кисточки на ушах как у рыси!'
    },
    {
        'id': 3,
        'name': 'Сфинкс',
        'image': '/static/cats/3.jpg',
        'description': 'Бесшёрстная порода, известная своей экзотической внешностью и собачьей преданностью хозяину.',
        'fact': 'Температура тела у сфинксов на 4°C выше, чем у других кошек!'
    },
    {
        'id': 4,
        'name': 'Британская короткошёрстная',
        'image': '/static/cats/4.jpg',
        'description': 'Классическая порода с плюшевой шерстью и круглыми глазами. Независимые, но преданные.',
        'fact': 'Знаменитый Чеширский кот из Алисы в Стране чудес был именно британцем!'
    },
    {
        'id': 5,
        'name': 'Сиамская',
        'image': '/static/cats/5.jpg',
        'description': 'Одна из самых узнаваемых пород с ярко-голубыми глазами и колор-поинтовым окрасом. Очень разговорчивые и социальные.',
        'fact': 'Сиамские кошки могут жить до 20 лет и более!'
    },
    {
        'id': 6,
        'name': 'Шотландская вислоухая',
        'image': '/static/cats/6.jpg',
        'description': 'Известны своими загнутыми вперёд ушками. Дружелюбные, спокойные и хорошо уживаются с другими животными.',
        'fact': 'Все шотландские вислоухие происходят от одной кошки по имени Сьюзи! P.S на фото мой кот :)'
    },
    {
        'id': 7,
        'name': 'Бенгальская',
        'image': '/static/cats/7.jpg',
        'description': 'Порода с леопардовым окрасом, активная и энергичная. Любят воду и могут научиться включать кран.',
        'fact': 'Бенгалы - гибрид домашней кошки и азиатского леопардового кота!'
    },
    {
        'id': 8,
        'name': 'Норвежская лесная',
        'image': '/static/cats/8.jpg',
        'description': 'Крупные кошки с густой шерстью, приспособленные к холодному климату. Отличные охотники и лазальщики.',
        'fact': 'Их мех водонепроницаем, а между пальцами есть пучки шерсти как у рыси!'
    },
    {
        'id': 9,
        'name': 'Абиссинская',
        'image': '/static/cats/9.jpg',
        'description': 'Одна из древнейших пород, похожие на изображения кошек Древнего Египта. Очень активные и любопытные.',
        'fact': 'Их шерсть имеет уникальный тикированный окрас - каждый волосок имеет несколько цветовых полос!'
    },
    {
        'id': 10,
        'name': 'Персидская',
        'image': '/static/cats/10.jpg',
        'description': 'Классическая длинношёрстная порода с плоской мордочкой. Спокойные, ласковые и немного флегматичные.',
        'fact': 'Персы требуют ежедневного расчёсывания, чтобы их шерсть не спутывалась!'
    }
]

# Вопросы для теста
QUESTIONS = [
    {
        'id': 1,
        'text': 'Какая порода кошек известна как "тряпичная кукла" и самая ласковая в мире?',
        'options': ['Мейн-кун', 'Регдолл', 'Сфинкс', 'Британская'],
        'correct': 1
    },
    {
        'id': 2,
        'text': 'Какая порода является самой крупной домашней кошкой?',
        'options': ['Сиамская', 'Бенгальская', 'Мейн-кун', 'Норвежская лесная'],
        'correct': 2
    },
    {
        'id': 3,
        'text': 'Какие кошки рождаются без шерсти?',
        'options': ['Персидская', 'Сфинкс', 'Абиссинская', 'Шотландская вислоухая'],
        'correct': 1
    },
    {
        'id': 4,
        'text': 'Порода с леопардовым окрасом, любящая воду:',
        'options': ['Британская', 'Бенгальская', 'Персидская', 'Регдолл'],
        'correct': 1
    },
    {
        'id': 5,
        'text': 'Какие кошки имеют загнутые вперёд ушки?',
        'options': ['Сиамская', 'Шотландская вислоухая', 'Мейн-кун', 'Абиссинская'],
        'correct': 1
    },
    {
        'id': 6,
        'text': 'Порода, похожая на кошек Древнего Египта:',
        'options': ['Персидская', 'Абиссинская', 'Норвежская лесная', 'Британская'],
        'correct': 1
    },
    {
        'id': 7,
        'text': 'Какие кошки имеют водонепроницаемую шерсть?',
        'options': ['Сфинкс', 'Персидская', 'Норвежская лесная', 'Регдолл'],
        'correct': 2
    },
    {
        'id': 8,
        'text': 'Порода, ставшая прообразом Чеширского кота:',
        'options': ['Британская короткошёрстная', 'Сиамская', 'Мейн-кун', 'Бенгальская'],
        'correct': 0
    },
    {
        'id': 9,
        'text': 'Какие кошки самые разговорчивые?',
        'options': ['Британская', 'Регдолл', 'Сиамская', 'Персидская'],
        'correct': 2
    },
    {
        'id': 10,
        'text': 'Порода с плоской мордочкой, требующая ежедневного ухода:',
        'options': ['Сфинкс', 'Бенгальская', 'Персидская', 'Абиссинская'],
        'correct': 2
    }
]

# Стили
STYLE = '''
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    body {
        background: linear-gradient(135deg, #f5f0ff 0%, #e6e0ff 100%);
        color: #333;
        min-height: 100vh;
        padding: 20px;
    }

    .container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 20px;
    }
    
    header {
        background: linear-gradient(to right, #8a2be2, #4b0082);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 5px 15px rgba(139, 0, 139, 0.3);
        text-align: center;
    }
    
    h1 {
        font-size: 2.8rem;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .tagline {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 20px;
    }
    
    .nav-buttons {
        display: flex;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
    }
    
    .btn {
        padding: 12px 25px;
        border: none;
        border-radius: 25px;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
        display: inline-block;
        text-align: center;
    }
    
    .btn-primary {
        background: #9370db;
        color: white;
    }
    
    .btn-primary:hover {
        background: #8a2be2;
        transform: translateY(-2px);
        box-shadow: 0 5px 10px rgba(138, 43, 226, 0.4);
    }
    
    .btn-secondary {
        background: #2c003e;
        color: white;
    }
    
    .btn-secondary:hover {
        background: #000000;
        transform: translateY(-2px);
    }
    
    .btn-success {
        background: #20b2aa;
        color: white;
    }
    
    .btn-success:hover {
        background: #008b8b;
    }
    
    .btn-warning {
        background: #ff69b4;
        color: white;
    }
    
    .btn-warning:hover {
        background: #ff1493;
    }
    
    .cat-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
        gap: 25px;
        margin: 30px 0;
    }
    
    .cat-card {
        background: white;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease;
        border: 2px solid #e6e0ff;
    }
    
    .cat-card:hover {
        transform: translateY(-5px);
        border-color: #9370db;
    }
    
    .cat-image {
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-bottom: 3px solid #9370db;
    }
    
    .cat-info {
        padding: 20px;
    }
    
    .cat-name {
        color: #4b0082;
        font-size: 1.5rem;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .cat-name i {
        color: #ff69b4;
    }
    
    .cat-description {
        color: #555;
        line-height: 1.6;
        font-size: 0.95rem;
    }
    
    .cat-fact {
        background: #f0e6ff;
        padding: 10px 15px;
        border-radius: 10px;
        margin-top: 10px;
        font-style: italic;
        border-left: 4px solid #9370db;
    }
    
    .test-container {
        background: white;
        border-radius: 15px;
        padding: 30px;
        margin: 30px 0;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    }
    
    .question-card {
        background: #f8f5ff;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        border-left: 5px solid #9370db;
    }
    
    .options {
        display: grid;
        gap: 10px;
        margin: 15px 0;
    }
    
    .option {
        background: white;
        padding: 12px 15px;
        border-radius: 8px;
        border: 2px solid #e6e0ff;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .option:hover {
        background: #f0e6ff;
        border-color: #9370db;
    }
    
    .option.selected {
        background: #9370db;
        color: white;
        border-color: #4b0082;
    }
    
    .result-box {
        background: linear-gradient(135deg, #8a2be2, #4b0082);
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin: 30px 0;
    }
    
    .score {
        font-size: 3rem;
        font-weight: bold;
        margin: 20px 0;
        color: #ffd700;
    }
    
    .feedback {
        font-size: 1.2rem;
        margin: 15px 0;
    }
    
    .cat-emoji {
        font-size: 2rem;
        margin: 0 10px;
    }
    
    footer {
        text-align: center;
        margin-top: 40px;
        padding: 20px;
        color: #666;
        border-top: 2px solid #e6e0ff;
    }
    
    .highlight {
        color: #8a2be2;
        font-weight: bold;
    }
    
    .progress-bar {
        height: 10px;
        background: #e6e0ff;
        border-radius: 5px;
        margin: 20px 0;
        overflow: hidden;
    }
    
    .progress {
        height: 100%;
        background: linear-gradient(to right, #9370db, #8a2be2);
        width: 0%;
        transition: width 0.5s ease;
    }
    
    /* Стили для формы регистрации */
    .auth-container {
        background: white;
        border-radius: 15px;
        padding: 30px;
        margin: 30px auto;
        max-width: 500px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    }
    
    .auth-form {
        display: flex;
        flex-direction: column;
        gap: 20px;
    }
    
    .form-group {
        display: flex;
        flex-direction: column;
        gap: 8px;
    }
    
    .form-label {
        color: #4b0082;
        font-weight: bold;
    }
    
    .form-input {
        padding: 12px 15px;
        border: 2px solid #e6e0ff;
        border-radius: 10px;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .form-input:focus {
        outline: none;
        border-color: #9370db;
        box-shadow: 0 0 0 3px rgba(147, 112, 219, 0.2);
    }
    
    .form-error {
        color: #dc3545;
        background: #ffe6e6;
        padding: 10px;
        border-radius: 8px;
        border-left: 4px solid #dc3545;
        margin: 10px 0;
    }
    
    .form-success {
        color: #28a745;
        background: #e6ffe6;
        padding: 10px;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin: 10px 0;
    }
    
    .auth-links {
        text-align: center;
        margin-top: 20px;
        padding-top: 20px;
        border-top: 2px solid #e6e0ff;
    }
    
    .user-info {
        background: rgba(255, 255, 255, 0.2);
        padding: 10px 20px;
        border-radius: 20px;
        margin-bottom: 15px;
        display: inline-block;
    }
    
    @media (max-width: 768px) {
        .cat-grid {
            grid-template-columns: 1fr;
        }
        
        h1 {
            font-size: 2rem;
        }
        
        .nav-buttons {
            flex-direction: column;
            align-items: center;
        }
        
        .btn {
            width: 100%;
            max-width: 300px;
        }
    }
</style>
'''

def get_base_html(content="", user=None):
    """Создаёт базовый HTML с навигацией"""
    user_info = ""
    nav_buttons = ""
    
    if user:
        user_info = f'''
        <div class="user-info">
            👋 Привет, <strong>{user['username']}</strong>! 
            <a href="/profile" style="color: #ff69b4; margin-left: 10px;">Мой профиль</a>
            <a href="/logout" style="color: #fff; background: #ff69b4; padding: 5px 10px; border-radius: 10px; margin-left: 10px; text-decoration: none;">Выйти</a>
        </div>
        '''
        
        nav_buttons = f'''
        <div class="nav-buttons">
            <a href="/" class="btn btn-primary">
                <i class="fas fa-home"></i> Все породы
            </a>
            <a href="/test" class="btn btn-secondary">
                <i class="fas fa-graduation-cap"></i> Пройти тест
            </a>
            <a href="/stats" class="btn btn-success">
                <i class="fas fa-chart-bar"></i> Статистика
            </a>
        </div>
        '''
    else:
        nav_buttons = f'''
        <div class="nav-buttons">
            <a href="/" class="btn btn-primary">
                <i class="fas fa-home"></i> Все породы
            </a>
            <a href="/test" class="btn btn-secondary">
                <i class="fas fa-graduation-cap"></i> Пройти тест
            </a>
            <a href="/stats" class="btn btn-success">
                <i class="fas fa-chart-bar"></i> Статистика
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
    <title>🐱 КОТОсайт. Создатель: Анастасия - Обучение о кошках</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    {STYLE}
</head>
<body>
    <div class="container">
        <header>
            <h1><i class="fas fa-paw"></i> КОТОсайт</h1>
            <p class="tagline">Всё о самых прекрасных созданиях на планете!</p>
            {user_info}
            {nav_buttons}
        </header>
        
        {content}
        
        <footer>
            <p>Сделано с <i class="fas fa-heart" style="color:#ff69b4"></i> для всех любителей кошек</p>
            <p>© 2024 КОТОсайт | Все породы реальны, все кошки прекрасны!</p>
        </footer>
    </div>
</body>
</html>
'''