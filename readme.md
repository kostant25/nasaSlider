# Слайдер фотографий — Django проект

Проект на Django 5.2 с галереей фотографий, управляемой через админ-панель. Слайдер на главной странице с возможностью просмотра в полноэкранном режиме.

## Требования

- Python 3.10+
- pip

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <url-репозитория> slider
cd slider
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

### 3. Активация виртуального окружения

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Установка зависимостей

```bash
pip install -r req.pip
```

> **Примечание:** Файл зависимостей называется `req.pip`. Если используется `requirements.txt`, выполните:
> ```bash
> pip install -r requirements.txt
> ```
> (при необходимости создайте `requirements.txt` с тем же содержимым, что и `req.pip`)

### 5. Применение миграций

```bash
python manage.py migrate
```

### 6. Создание суперпользователя

```bash
python manage.py createsuperuser
```

Введите имя пользователя, email и пароль для доступа в админ-панель. Пароль потребуется для входа в админку.

### 7. Запуск сервера

```bash
python manage.py runserver
```

Сайт будет доступен по адресу: http://127.0.0.1:8000/

Админ-панель: http://127.0.0.1:8000/admin/

## Структура проекта

- `config/` — настройки Django
- `gallery/` — приложение галереи (модель SliderItem, админка, представления)
- `templates/gallery/` — HTML-шаблоны
- `static/` — статические файлы (CSS, JS, изображения)
- `media/` — загружаемые файлы (создаётся автоматически)
- `figma_design/` — спецификация макета из Figma

## Добавление фотографий

1. Войдите в админ-панель: http://127.0.0.1:8000/admin/
2. Перейдите в раздел **Элементы слайдера**
3. Нажмите **Добавить элемент слайдера**
4. Заполните название, загрузите изображение через Filer, укажите порядок
5. Сохраните

Элементы можно перетаскивать для изменения порядка (drag & drop).

## Технологии

- Django 5.2
- django-filer — управление файлами и изображениями
- django-admin-sortable2 — сортировка в админке
- easy-thumbnails — миниатюры изображений
- Bootstrap 5 — вёрстка
- Slick Slider — карусель на главной странице
- jQuery

## Git — первые коммиты

```bash
git init
git add .
git commit -m "Initial commit: Django slider project"
```

Для добавления в удалённый репозиторий:

```bash
git remote add origin <url-репозитория>
git branch -M main
git push -u origin main
```
