# Резюме Yurii Ihnatov — лабораторна робота №5 (Flask)

## Опис

Односторінковий сайт-резюме Middle Front-End розробника Юрія Ігнатова, створений на Flask. Проєкт містить такі сторінки:

- `Головна`: представлення, позиція, основні досягнення.
- `Про резюме`: коротка біографія, ключові принципи, освіта.
- `Досвід`: комерційні проєкти, досягнення, інструменти.
- `Навички`: технічний стек, soft skills, сертифікації.
- `Контакти`: форма зворотного зв’язку та контактні дані.

## Вимоги

- Python 3.10+
- Pip
- (опційно) віртуальне середовище для залежностей

## Структура

```
лабораторна 5/
├── app.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── about.html
│   ├── experience.html
│   ├── skills.html
│   └── contact.html
└── static/
    ├── css/
    │   └── custom.css
    └── docs/
        └── Yurii_Ihnatov_CV.pdf
```

## Запуск локально

```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Відкрити у браузері `http://127.0.0.1:5000/`.

## Деплой на Render

Детальна інструкція для деплою на Render знаходиться в файлі [DEPLOY.md](DEPLOY.md)

**Швидкий старт:**
1. Зареєструйтеся на https://render.com
2. Підключіть GitHub репозиторій
3. Створіть Web Service з налаштуваннями:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --bind 0.0.0.0:$PORT app:app`
   - Додайте Environment Variable: `SECRET_KEY` (випадковий ключ)
4. Натисніть "Create Web Service"

## Матеріали для звіту

- Скріншоти кожної сторінки (повний екран з панеллю задач).
- Скріншот IDE з кодом `app.py` і шаблонів.
- Опис налаштування віртуального середовища та запуску.
- Посилання на репозиторій або архів з проєктом.
- Посилання на задеплоєний сайт на Render.
- Оновлений PDF (`static/docs/Yurii_Ihnatov_CV.pdf`) або власна версія.

