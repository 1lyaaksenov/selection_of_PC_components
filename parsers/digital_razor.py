from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from bs4 import BeautifulSoup
from openpyxl import Workbook

import time

CATALOG_URL = "https://digital-razor.ru/game-computers/ready-pc/"

NEEDED_COMPONENTS = {
    "Процессор": "Процессор",
    "Системная плата": "Материнская плата",
    "Материнская плата": "Материнская плата",
    "Видеокарта": "Видеокарта",
    "Оперативная память": "Оперативная память",
    "Системный накопитель": "SSD",
    "SSD": "SSD",
    "Охлаждение": "Система охлаждения",
    "Блок питания": "Блок питания",
    "Корпус": "Корпус"
}

EXCEL_COLUMNS = [
    "Процессор",
    "Материнская плата",
    "Видеокарта",
    "Оперативная память",
    "SSD",
    "Система охлаждения",
    "Блок питания",
    "Корпус",
    "Цена"
]


def create_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )


def scroll(driver):
    last = driver.execute_script("return document.body.scrollHeight")

    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        new = driver.execute_script("return document.body.scrollHeight")
        if new == last:
            break
        last = new


def get_builds(driver):
    driver.get(CATALOG_URL)
    time.sleep(5)
    scroll(driver)
    time.sleep(3)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    cards = soup.find_all("div", class_="pc-card")

    print("Найдено:", len(cards))

    builds = []

    for card in cards:
        price = card.find("div", class_="pc-card__price")
        price_text = price.get_text(" ", strip=True) if price else "Нет цены"

        link = None
        a = card.find("a", href=True)

        if a:
            href = a["href"]
            link = href if href.startswith("http") else "https://digital-razor.ru" + href

        if not link:
            continue

        builds.append({
            "url": link,
            "price": price_text
        })

    return builds


def parse_build(driver, build):
    driver.get(build["url"])
    time.sleep(4)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    result = {"Цена": build["price"]}

    items = soup.find_all("li", class_="configuration-card__list-item")

    for item in items:
        t = item.find("div", class_="configuration-card__list-item-type")
        n = item.find("div", class_="configuration-card__list-item-name")

        if not t or not n:
            continue

        key = t.get_text(strip=True)
        val = n.get_text(" ", strip=True)

        if key in NEEDED_COMPONENTS:
            result[NEEDED_COMPONENTS[key]] = val

    return result


def save(builds):
    wb = Workbook()
    ws = wb.active

    for c, h in enumerate(EXCEL_COLUMNS, 1):
        ws.cell(1, c, h)

    for r, b in enumerate(builds, 2):
        for c, h in enumerate(EXCEL_COLUMNS, 1):
            ws.cell(r, c, b.get(h, ""))

    wb.save("digital_razor.xlsx")
    print("Сохранено")


def main():
    driver = create_driver()

    try:
        builds = get_builds(driver)

        data = []

        for b in builds:
            try:
                data.append(parse_build(driver, b))
            except Exception as e:
                print("Ошибка:", e)

        save(data)

    finally:
        driver.quit()


if __name__ == "__main__":
    main()