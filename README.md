# TaskBoard Api - бекенд для приложения трекера задач
Я сделал это потому что было скучно

## Установка и запуск

### 1. Создание виртуального окружения

```bash
python3 -m venv venv
```

### 2. Активация виртуального окружения

```bash
source venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск приложения

```bash
uvicorn src.main:app --reload
```