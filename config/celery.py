import os

from celery import Celery

ENV = os.getenv("DJANGO_ENV", "dev")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"config.settings.{ENV}")

app = Celery("config")

app.config_from_object(
    "django.conf:settings",
    namespace="CELERY"
)

app.autodiscover_tasks()