# Sstudy-platform-

Учебная платформа с системой квизов, учебными материалами и отслеживанием прогресса студентов.

> Серікбай Дінмұхаммед | Учебный pet-проект | КБТУ, 3 курс, Информационные системы

---

## 🛠 Стек технологий

**Backend:** Python 3.12, Django 5, Django REST Framework, SimpleJWT  
**Frontend:** Angular 15, TypeScript, Bootstrap  
**База данных:** MySQL  

---

## ⚙️ Функциональность

- 🔐 JWT-аутентификация (регистрация, вход, выход, сброс пароля)
- 👤 Роли пользователей: студент / преподаватель
- 📝 Квизы трёх типов: multiple choice, true/false, short answer
- 📊 Дашборд прогресса: streak, средний балл, достижения
- 📚 Учебные материалы с тегами, фильтрацией и закладками
- 🏆 Система достижений (5 типов бейджей)

---

## 🚀 Запуск проекта

### Backend
```bash
cd ai_backend
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data   # тестовые данные
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
ng serve
```

Открыть: http://localhost:4200  
API: http://localhost:8000/api/

---

## 📁 Структура проекта

ai_backend/
├── users/        # аутентификация, роли
├── materials/    # учебные материалы
├── quizzes/      # квизы и ответы студентов
└── progress/     # прогресс, streak, достижения
frontend/src/app/
├── modules/      # auth, materials, quizzes, progress
├── services/     # HTTP-сервисы для каждого модуля
├── models/       # TypeScript-интерфейсы
└── core/         # JWT interceptor, auth guard

---

## 📸 Скриншоты

| Вход | Квиз | Прогресс |
|------|------|----------|
| ![login](screenshots/login.png) | ![quiz](screenshots/quiz.png) | ![progress](screenshots/progress.png) |

---

## 🔌 API endpoints (основные)

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/users/register/` | Регистрация |
| GET | `/api/materials/` | Список материалов |
| GET | `/api/progress/dashboard/` | Дашборд прогресса |

---

## 📌 Статус проекта

Не завершен. Реализован backend и основной frontend.  
