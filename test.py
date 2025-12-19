from flask import Flask, render_template_string, request
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'секретный-ключ-для-теста-123'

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
        max-width: 800px;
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
    
    @media (max-width: 768px) {
        h1 {
            font-size: 2rem;
        }
        
        .btn {
            width: 100%;
            max-width: 300px;
        }
    }
</style>
'''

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

def get_base_html(content=""):
    """Создаёт базовый HTML для теста"""
    return f'''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🐱 Тест: Насколько хорошо вы знаете кошек?</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    {STYLE}
</head>
<body>
    <div class="container">
        <header>
            <h1><i class="fas fa-paw"></i> Тест о кошках</h1>
            <p class="tagline">Проверьте свои знания о породах кошек!</p>
        </header>
        
        {content}
        
        <footer>
            <p>Сделано с <i class="fas fa-heart" style="color:#ff69b4"></i> для всех любителей кошек</p>
            <p>© 2024 Тест о кошках | 10 вопросов о породах</p>
        </footer>
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def test():
    """Страница теста"""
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
                <p style="color: rgba(255, 255, 255, 0.9); font-size: 0.9rem; margin-top: 10px;">
                    <i class="fas fa-clock"></i> Дата прохождения: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
                </p>
            </div>
            
            <div style="display: flex; gap: 15px; justify-content: center;">
                <a href="/" class="btn btn-primary">
                    <i class="fas fa-redo"></i> Пройти тест снова
                </a>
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
        
        return get_base_html(results_html)
    
    # GET запрос - показываем тест
    test_html = f'''
    <div class="test-container">
        <h2 style="color: #4b0082; margin-bottom: 10px;">
            <i class="fas fa-graduation-cap"></i> Тест: Насколько хорошо вы знаете кошек?
        </h2>
        
        <p style="color: #666; margin-bottom: 20px;">
            Ответьте на {len(QUESTIONS)} вопросов о породах кошек. После завершения вы узнаете свой результат и получите обратную связь.
        </p>
        
        <div style="background: #f0e6ff; padding: 15px; border-radius: 10px; margin-bottom: 20px;">
            <p><strong><i class="fas fa-info-circle"></i> Инструкция:</strong></p>
            <p>Выберите один правильный ответ для каждого вопроса. После ответа на все вопросы нажмите кнопку "Проверить ответы".</p>
        </div>
        
        <form method="POST" action="/">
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
    
    return get_base_html(test_html)

if __name__ == '__main__':
    print("=" * 60)
    print("🐱 ТЕСТ О КОШКАХ запущен!")
    print("🌐 Откройте в браузере: http://localhost:5001")
    print("=" * 60)
    print("\n📋 О ТЕСТЕ:")
    print(f"• {len(QUESTIONS)} вопросов о породах кошек")
    print("• Автоматическая проверка ответов")
    print("• Результат с обратной связью")
    print("=" * 60)
    
    app.run(debug=True, port=5001, use_reloader=False)