# Інструкція для деплою на Render

## Підготовка до деплою

### 1. Перевірка файлів

Переконайтеся, що у проєкті є такі файли:
- ✅ `app.py` - головний файл Flask додатку
- ✅ `requirements.txt` - залежності Python (включає Flask та gunicorn)
- ✅ `runtime.txt` - версія Python
- ✅ `.gitignore` - ігнорування файлів для git

### 2. Закомітьте всі зміни в GitHub

```bash
# Перевірте статус
git status

# Додайте всі зміни
git add -A

# Зробіть коміт
git commit -m "Prepare for Render deployment: add validation, update dependencies"

# Запуште в GitHub
git push origin master
```

## Деплой на Render

### Крок 1: Створення акаунту на Render

1. Перейдіть на https://render.com
2. Натисніть **"Get Started for Free"**
3. Зареєструйтеся через GitHub (рекомендовано) або email

### Крок 2: Підключення GitHub репозиторію

1. Після входу натисніть **"New +"** → **"Web Service"**
2. Підключіть ваш GitHub акаунт (якщо ще не підключено)
3. Виберіть репозиторій з вашим Flask проєктом
4. Виберіть гілку (зазвичай `master` або `main`)

### Крок 3: Налаштування Web Service

Заповніть форму з такими параметрами:

**Basic Settings:**
- **Name:** `yurii-ihnatov-resume` (або будь-яка назва)
- **Region:** `Frankfurt` (найближчий до України)
- **Branch:** `master` (або ваша гілка)
- **Runtime:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn --bind 0.0.0.0:$PORT "app:create_app()"`

**Advanced Settings (опційно):**
- **Environment:** `Python 3`
- **Python Version:** `3.13.0` (з runtime.txt)

### Крок 4: Налаштування Environment Variables

Натисніть **"Advanced"** → **"Add Environment Variable"**:

- **Key:** `SECRET_KEY`
- **Value:** Згенеруйте випадковий ключ (наприклад, через Python: `python -c "import secrets; print(secrets.token_hex(32))"`)

Або використайте:
```
SECRET_KEY=your-super-secret-key-here-change-this-in-production
```

### Крок 5: Деплой

1. Натисніть **"Create Web Service"**
2. Render почне автоматичний деплой
3. Процес займе 3-5 хвилин
4. Після успішного деплою ви отримаєте URL типу: `https://yurii-ihnatov-resume.onrender.com`

## Після деплою

### Перевірка роботи

1. Відкрийте URL вашого сайту
2. Перевірте всі сторінки:
   - Головна (`/`)
   - Про резюме (`/about`)
   - Досвід (`/experience`)
   - Навички (`/skills`)
   - Контакти (`/contact`)
3. Перевірте перемикання мови (UA/EN)
4. Протестуйте форму контактів

### Важливі моменти

⚠️ **Cold Start:** Після 15 хвилин без активності сервіс "засинає". Перший запит після цього може займати 20-40 секунд.

💡 **Рекомендації:**
- Для production використовуйте платний тариф Render
- Або налаштуйте cron job для "прокидання" сервісу
- Або використовуйте інші хостинги (Heroku, Railway, Fly.io)

## Troubleshooting

### Помилка при деплої

1. Перевірте логи в Render Dashboard → Logs
2. Переконайтеся, що `requirements.txt` містить всі залежності
3. Перевірте, що `Start Command` правильний: `gunicorn app:create_app()`

### Сайт не відкривається

1. Перевірте, чи сервіс запущений (Status має бути "Live")
2. Перевірте логи на помилки
3. Переконайтеся, що порт налаштований правильно (Render автоматично встановлює PORT)

### Помилки з сесіями

1. Переконайтеся, що `SECRET_KEY` встановлений в Environment Variables
2. Перезапустіть сервіс після зміни SECRET_KEY

## Оновлення сайту

Після змін у коді:

```bash
# Зробіть зміни локально
git add -A
git commit -m "Update description"
git push origin master
```

Render автоматично виявить зміни і перезапустить деплой.

## Корисні посилання

- [Render Documentation](https://render.com/docs)
- [Flask on Render](https://render.com/docs/deploy-flask)
- [Gunicorn Documentation](https://gunicorn.org/)

