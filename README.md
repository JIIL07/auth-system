# Django Authentication & Authorization System

Система аутентификации и авторизации на Django REST Framework с PostgreSQL.

## Быстрый старт

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Настройка базы данных
```bash
# Создайте базу данных PostgreSQL
createdb auth_system_db

# Скопируйте переменные окружения
cp env_example.txt .env
# Отредактируйте .env файл с вашими настройками
```

### 3. Инициализация
```bash
python init_db.py
```

### 4. Запуск сервера
```bash
python manage.py runserver
```

## API Endpoints

### Аутентификация
- `POST /api/auth/register/` - Регистрация
- `POST /api/auth/login/` - Вход
- `POST /api/auth/logout/` - Выход
- `GET /api/auth/me/` - Профиль пользователя

### Бизнес-логика
- `GET /api/products/` - Список товаров
- `POST /api/products/` - Создание товара
- `GET /api/products/{id}/` - Детали товара
- `PUT /api/products/{id}/` - Обновление товара
- `DELETE /api/products/{id}/` - Удаление товара

### Админ API (только для админов)
- `GET /api/admin/roles/` - Список ролей
- `GET /api/admin/business-elements/` - Бизнес-элементы
- `GET /api/admin/access-rules/` - Правила доступа
- `POST /api/admin/access-rules/` - Создание правила доступа
- `PUT /api/admin/access-rules/{id}/` - Обновление правила доступа
- `DELETE /api/admin/access-rules/{id}/` - Удаление правила доступа

## Роли и права

- **admin** - полный доступ ко всем ресурсам
- **manager** - может создавать/редактировать все товары
- **user** - может создавать/редактировать только свои товары
- **guest** - только чтение

## Тестовые пользователи

После инициализации доступны:
- `admin@example.com` / `admin123` (Admin)
- `manager@example.com` / `test123` (Manager)  
- `user@example.com` / `test123` (User)

### Админ токен
```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImFkbWluQGV4YW1wbGUuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzYxMTQzMDk2LCJpYXQiOjE3NjEwNTY2OTZ9.EXqoI8hHDbTFi5iWEMmBSM_OKmmOylyalBmKGpMGltI
```

## Примеры запросов

### Регистрация
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"first_name": "John", "last_name": "Doe", "email": "john@example.com", "password": "password123", "password_confirm": "password123"}'
```

### Вход
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "admin123"}'
```

### Создание товара
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Product Name", "price": 100.00}'
```

### Админ API
```bash
# Получить все роли
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImFkbWluQGV4YW1wbGUuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzYxMTQzMDk2LCJpYXQiOjE3NjEwNTY2OTZ9.EXqoI8hHDbTFi5iWEMmBSM_OKmmOylyalBmKGpMGltI" \
  http://localhost:8000/api/admin/roles/

# Получить правила доступа
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImFkbWluQGV4YW1wbGUuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzYxMTQzMDk2LCJpYXQiOjE3NjEwNTY2OTZ9.EXqoI8hHDbTFi5iWEMmBSM_OKmmOylyalBmKGpMGltI" \
  http://localhost:8000/api/admin/access-rules/

# Обновить правило доступа (ID=2)
curl -X PUT -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImFkbWluQGV4YW1wbGUuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzYxMTQzMDk2LCJpYXQiOjE3NjEwNTY2OTZ9.EXqoI8hHDbTFi5iWEMmBSM_OKmmOylyalBmKGpMGltI" \
  -H "Content-Type: application/json" \
  -d '{"role": 1, "element": 2, "read_permission": true, "create_permission": true}' \
  http://localhost:8000/api/admin/access-rules/2/
```

## Технологии

- Django 4.2.7
- Django REST Framework 3.14.0
- PostgreSQL
- JWT токены
- bcrypt для паролей
- CORS поддержка

## Структура проекта

```
├── apps/
│   ├── authentication/     # Аутентификация
│   ├── authorization/      # Авторизация
│   └── business/          # Бизнес-логика
├── config/                # Настройки Django
├── fixtures/              # Тестовые данные
└── requirements.txt       # Зависимости
```