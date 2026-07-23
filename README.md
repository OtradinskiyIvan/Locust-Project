# Locust Pet Project

Простой проект для знакомства с [Locust](https://locust.io/) — инструментом нагрузочного тестирования.

## Структура

```
locust-pet-project/
├── app/                    # Тестовый FastAPI сервер
│   ├── main.py            # CRUD эндпоинты
│   └── requirements.txt
├── locust_tests/           # Locust-сценарии
│   ├── locustfile.py      # Базовый: HttpUser + @task с весами
│   └── advanced.py        # Продвинутый: SequentialTaskSet, TaskSet
├── Dockerfile.app
├── docker-compose.yml     # Поднимает app + master + worker
└── README.md
```

## Запуск

```bash
docker-compose up --scale locust-worker=2
```

- **Web UI Locust**: http://localhost:8089
- **API сервер**: http://localhost:8000
- **Swagger docs**: http://localhost:8000/docs

## Что попробовать в Locust UI

1. Укажите количество пользователей (например, 10) и rate (5 в секунду)
2. Наблюдайте графики RPS, времени ответа, количества ошибок
3. Переключитесь на вкладку Charts, Failures, Exceptions
4. Скачайте отчёт: кнопка **Download report**

## Headless режим (без UI)

```bash
docker-compose run --rm locust-worker \
  -f /mnt/locust/locustfile.py --worker --master-host locust-master
```

Или запустите мастер отдельно:

```bash
docker-compose run --rm --service-ports locust-master \
  -f /mnt/locust/advanced.py --master -H http://app:8000 \
  -u 20 -r 5 --run-time 30s --headless --html report.html
```

## Сценарии

### `locustfile.py` — базовый
- `list_items` (weight 3) — GET /items
- `get_item` (weight 2) — GET /items/1
- `health_check` (weight 1) — GET /health

### `advanced.py` — продвинутый
- `CreateGetDeleteSequence` — создать → получить → удалить (через SequentialTaskSet)
- `BrowseItems` — создать → посмотреть список → удалить всё
