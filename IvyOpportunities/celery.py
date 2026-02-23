# IvyOpportunities/celery.py
import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "IvyOpportunities.settings")
app = Celery("IvyOpportunities", broker="redis://localhost:6379/0")
app.autodiscover_tasks()

# opportunities/tasks.py
from celery import shared_task
from .scraper import scrape_opportunities

@shared_task
def run_scraper():
    scrape_opportunities()