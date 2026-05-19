from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager

from bs4 import BeautifulSoup

import pandas as pd
import time


BASE_URL = "https://www.regard.ru"
CATALOG_URL = f"{BASE_URL}/configurations"


def create_driver():

    options = Options()

    options.add_argument("--start-maximized")

    options.add_argument(
        "--disable-blink-features=AutomationControlled"
    )

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    return driver


def get_build_links(driver):

    print("Открываем Regard...")

    driver.get(CATALOG_URL)

    time.sleep(8)

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    links = []

    items = soup.find_all(
        "a",
        class_="ComputerConfigItem_itemTitle__hxgZj"
    )

    for item in items:

        href = item.get("href")

        if href:

            full_url = BASE_URL + href

            if full_url not in links:
                links.append(full_url)

    return links


def parse_build(driver, url):

    print(f"\nПарсим:\n{url}")

    driver.get(url)

    time.sleep(5)

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    components = {
        "Процессор": "",
        "Материнская плата": "",
        "Видеокарта": "",
        "Оперативная память": "",
        "SSD": "",
        "Система охлаждения": "",
        "Блок питания": "",
        "Корпус": "",
        "Цена": ""
    }

    # Цена всей сборки
    total_price = soup.find(
        "span",
        class_="Price_price__m2aSe"
    )

    if total_price:
        components["Цена"] = total_price.get_text(
            " ",
            strip=True
        )

    items = soup.find_all(
        "div",
        class_="ContainsItem_wrap__zSznm"
    )

    for item in items:

        category = item.find(
            "p",
            class_="ContainsItem_slotTitle__cDlEW"
        )

        category_text = (
            category.get_text(strip=True).lower()
            if category else ""
        )

        title = item.find(
            "a",
            class_="ContainsItem_title__P76wn"
        )

        title_text = (
            title.get_text(" ", strip=True)
            if title else ""
        )

        desc = item.find(
            "p",
            class_="ContainsItem_desc__x3ehu"
        )

        desc_text = (
            desc.get_text(" ", strip=True)
            if desc else ""
        )

        full_text = f"{title_text} {desc_text}".strip()

        # Определяем комплектующее
        if "процессор" in category_text:
            components["Процессор"] = full_text

        elif (
            "материнская" in category_text
            or "системная плата" in category_text
        ):
            components["Материнская плата"] = full_text

        elif "видеокарта" in category_text:
            components["Видеокарта"] = full_text

        elif (
            "оперативная память" in category_text
            or "память" in category_text
        ):
            components["Оперативная память"] = full_text

        elif (
            "ssd" in category_text
            or "накопитель" in category_text
            or "nvme" in category_text
        ):
            components["SSD"] = full_text

        elif (
            "охлаждение" in category_text
            or "кулер" in category_text
            or "сжо" in category_text
        ):
            components["Система охлаждения"] = full_text

        elif "блок питания" in category_text:
            components["Блок питания"] = full_text

        elif "корпус" in category_text:
            components["Корпус"] = full_text

    return components


def main():

    driver = create_driver()

    try:

        links = get_build_links(driver)

        print(f"\nНайдено сборок: {len(links)}")

        all_builds = []

        for link in links:

            try:

                build = parse_build(driver, link)

                all_builds.append(build)

            except Exception as e:

                print(f"Ошибка: {e}")

        # Excel
        df = pd.DataFrame(all_builds)

        output_file = "regard_builds.xlsx"

        df.to_excel(
            output_file,
            index=False
        )

        print("\n========== RESULT ==========")
        print(f"Сохранено сборок: {len(all_builds)}")
        print(f"Excel файл: {output_file}")

    finally:

        driver.quit()


if __name__ == "__main__":
    main()