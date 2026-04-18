from selenium import webdriver
from bs4 import BeautifulSoup

def scrape_books():

    driver=webdriver.Chrome()
    driver.get("http://books.toscrape.com")

    soup=BeautifulSoup(driver.page_source,"html.parser")

    books=[]

    for b in soup.select(".product_pod"):

        books.append({
            "title":b.h3.a["title"],
            "url":b.h3.a["href"],
            "description":"Sample description"
        })

    driver.quit()
    return books