from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from .models import Book


def scrape_books():
    service = Service("C:/Users/sandi/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    driver.get("http://books.toscrape.com/")

    books = driver.find_elements(By.CLASS_NAME, "product_pod")

    # 🔥 clear old data
    Book.objects.all().delete()

    for book in books[:10]:
        title = book.find_element(By.TAG_NAME, "h3").text
        url = book.find_element(By.TAG_NAME, "a").get_attribute("href")

        # 🔥 open book page
        driver.get(url)

        try:
            description = driver.find_element(
                By.XPATH,
                '//div[@id="product_description"]/following-sibling::p'
            ).text
        except:
            description = title

        # 🔥 go back to main page BEFORE using book again
        driver.back()

        # 🔥 re-fetch books (VERY IMPORTANT)
        books = driver.find_elements(By.CLASS_NAME, "product_pod")
        book = books[books.index(book)] if book in books else books[0]

        # rating
        rating_class = book.find_element(By.CLASS_NAME, "star-rating").get_attribute("class")
        rating_text = rating_class.split()[-1]

        rating_map = {
            "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
        }

        rating = rating_map.get(rating_text, 0)

        Book.objects.create(
            title=title,
            author="Unknown",
            description=description,
            rating=rating,
            url=url
        )

    driver.quit()