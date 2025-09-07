# goit-pythonweb-hw-06

## Налаштування проекту

### 1. Клонування

```bash
git clone <repository-url>
cd goit-pythonweb-hw-06
```

### 2. Налаштування

```bash
# Створення віртуального середовища
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
# або .venv\Scripts\activate  # Windows

# Встановлення залежностей
pip install -r requirements.txt
```

### 3. Запуск бази даних

```bash
docker-compose up -d
```

### 4. Застосування міграцій

```bash
# Міграції вже створені в проекті, просто застосуйте їх
alembic upgrade head
```

### 5. Запуск проекту

```bash
python3 main.py
```

## Розробка

### Створення нових міграцій (після змін в models.py)

```bash
alembic revision --autogenerate -m "Describe your changes"
alembic upgrade head
```

### Корисні команди

```bash
# Перевірка статусу міграцій
alembic current

# Історія міграцій
alembic history

# Підключення до БД
docker exec -it goit-postgres-hw06 psql -U postgres -d postgres
```
