from celery import Celery

app = Celery(
    "movie_crawler_pipeline",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

app.conf.update(
    task_routes={
        "tasks.*": {"queue": "default"},
    },
    result_expires=3600,
)

# Important: ensures tasks are registered
import tasks
