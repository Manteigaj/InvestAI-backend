from datetime import timedelta

from celery import Celery

celery_app = Celery(
    "investai",
    broker="redis://redis:6379/0",
    include=["app.workers.tasks.update_prices"],
)

celery_app.conf.update(
    timezone="America/Sao_Paulo",
    enable_utc=True,
    beat_schedule={
        "update-asset-prices": {
            "task": "app.workers.tasks.update_prices.update_asset_prices",
            "schedule": timedelta(hours=1),
        },
    },
)
