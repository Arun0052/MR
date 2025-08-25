# core/scraper.py
import requests
from bs4 import BeautifulSoup
from celery import shared_task
from django.core.cache import cache

@shared_task(bind=True)
def scrape_apollo_testimonials(self):
    url = "https://www.apollohospitals.com/testimonials/"
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)

    # Save HTML to check what we actually got
    with open("/tmp/apollo_testimonials.html", "w", encoding="utf-8") as f:
        f.write(resp.text)

    soup = BeautifulSoup(resp.text, "html.parser")
    print("HTML title:", soup.title)

    testimonials = [t.text.strip() for t in soup.select(".testimonials_box p")]
    print("Extracted:", testimonials)

    # url = "https://www.apollohospitals.com/testimonials/"
    #
    # headers = {
    #     "User-Agent": (
    #         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    #         "AppleWebKit/537.36 (KHTML, like Gecko) "
    #         "Chrome/114.0.0.0 Safari/537.36"
    #     )
    # }
    #
    # response = requests.get(url, headers=headers, timeout=10)
    # response.raise_for_status()
    #
    # soup = BeautifulSoup(response.text, "html.parser")
    #
    # testimonials = [block.get_text(strip=True) for block in soup.select(".testimonials-card")]
    cache.set(self.request.id, testimonials, timeout=3600)

    return testimonials

