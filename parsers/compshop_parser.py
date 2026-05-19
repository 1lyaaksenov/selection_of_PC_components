import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

URL = "https://compshop.store/catalogcase"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Блоки характеристик
blocks = soup.find_all(
    "div",
    class_="js-block-header-descr"
)

all_builds = []

# Функция поиска характеристики
def find_value(lines, keywords):
    for line in lines:
        lower = line.lower()

        for keyword in keywords:
            if keyword in lower:
                return line

    return ""

for block_index, block in enumerate(blocks, start=1):

    html = str(block)

    # Разбиваем по br
    lines = re.split(r"<br\s*/?>", html)

    characteristics = []

    for line in lines:

        clean = BeautifulSoup(line, "html.parser").get_text(" ", strip=True)

        clean = (
            clean
            .replace("✅", "")
            .replace("💥", "")
            .replace("✔", "")
            .strip()
        )

        if clean:
            characteristics.append(clean)

    # Ищем комплектующие
    cpu = find_value(characteristics, [
        "ryzen",
        "intel",
        "i5",
        "i7",
        "i9"
    ])

    gpu = find_value(characteristics, [
        "rtx",
        "rx ",
        "geforce",
        "radeon"
    ])

    motherboard = find_value(characteristics, [
        "b650",
        "b550",
        "x670",
        "z790",
        "материн"
    ])

    ram = find_value(characteristics, [
        "ddr4",
        "ddr5",
        "оператив"
    ])

    ssd = find_value(characteristics, [
        "ssd",
        "nvme",
        "m.2"
    ])

    cooling = find_value(characteristics, [
        "охлажд",
        "water",
        "cooler",
        "сжо"
    ])

    psu = find_value(characteristics, [
        "w",
        "ватт",
        "блок питания",
        "80+"
    ])

    case = find_value(characteristics, [
        "корпус",
        "case"
    ])

    # Цена
    price = ""

    for line in characteristics:
        if "₽" in line or "руб" in line.lower():
            price = line
            break

    all_builds.append({
        "Процессор": cpu,
        "Материнская плата": motherboard,
        "Видеокарта": gpu,
        "Оперативная память": ram,
        "SSD": ssd,
        "Система охлаждения": cooling,
        "Блок питания": psu,
        "Корпус": case,
        "Цена": price
    })

# Excel
df = pd.DataFrame(all_builds)

output_file = "compshop_builds.xlsx"

df.to_excel(output_file, index=False)

print(f"\nНайдено сборок: {len(all_builds)}")
print(f"Excel сохранён: {output_file}")