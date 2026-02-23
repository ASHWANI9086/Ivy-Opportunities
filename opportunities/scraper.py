import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter, Retry
from django.db import IntegrityError
from .models import Opportunity
import logging
from urllib.parse import urljoin

logger = logging.getLogger(__name__)

# =============================
# SESSION WITH RETRY (IMPORTANT)
# =============================

def get_session():

    session = requests.Session()

    retries = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )

    adapter = HTTPAdapter(max_retries=retries)

    session.mount("http://", adapter)
    session.mount("https://", adapter)

    session.headers.update({
        "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120 Safari/537.36"
    })

    return session


session = get_session()


# =============================
# SAVE FUNCTION
# =============================

def save_opportunity(title, link, university, domain="General", description=""):

    if not link.startswith("http"):
        return

    try:
        Opportunity.objects.get_or_create(
            link=link,
            defaults={
                "title": title[:300],
                "university": university,
                "domain": domain,
                "description": description[:1000]
            }
        )

    except IntegrityError:
        pass


# =============================
# GENERIC SCRAPER
# =============================

def scrape_site(url, university):

    try:
        res = session.get(url, timeout=15)

        if res.status_code != 200:
            logger.warning(f"{university} returned {res.status_code}")
            return

        soup = BeautifulSoup(res.text, "html.parser")

        links = soup.find_all("a", href=True)

        count = 0

        for a in links:

            title = a.get_text(strip=True)
            href = a["href"]

            if not title or len(title) < 8:
                continue

            full_link = urljoin(url, href)

            if "http" not in full_link:
                continue

            save_opportunity(title, full_link, university)

            count += 1

        logger.info(f"✅ {university} scraped {count} items")

    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Network error {university}: {e}")

    except Exception as e:
        logger.error(f"❌ Parsing error {university}: {e}")


# =============================
# IVY LEAGUE SCRAPERS
# =============================

def scrape_harvard():
    scrape_site(
        "https://oge.harvard.edu/opportunities",
        "Harvard"
    )


def scrape_yale():
    scrape_site(
        "https://gsas.yale.edu/opportunities",
        "Yale"
    )


def scrape_princeton():
    scrape_site(
        "https://careerdevelopment.princeton.edu/channels/internships/",
        "Princeton"
    )


def scrape_columbia():
    scrape_site(
        "https://globalcenters.columbia.edu/opportunities",
        "Columbia"
    )


def scrape_cornell():
    scrape_site(
        "https://experience.cornell.edu/opportunities/",
        "Cornell"
    )


def scrape_upenn():
    scrape_site(
        "https://global.upenn.edu/programs",
        "UPenn"
    )


def scrape_brown():
    scrape_site(
        "https://careers.brown.edu/channels/internships/",
        "Brown"
    )


def scrape_dartmouth():
    scrape_site(
        "https://students.dartmouth.edu/career/opportunities",
        "Dartmouth"
    )


# =============================
# MASTER FUNCTION
# =============================

def scrape_all():

    scrapers = [
        scrape_harvard,
        scrape_yale,
        scrape_princeton,
        scrape_columbia,
        scrape_cornell,
        scrape_upenn,
        scrape_brown,
        scrape_dartmouth,
    ]

    for scraper in scrapers:

        try:
            scraper()
            print(f"✅ {scraper.__name__} done")

        except Exception as e:
            print(f"❌ {scraper.__name__} failed → {e}")