import sys
import os
import pandas as pd

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ml.features import (
    extract_int,
    extract_ram_gb,
    extract_ssd_gb,
    extract_psu_watt
)

from parsers.passmark_parser import PassMarkScraper
from ml.enricher import Enricher
from ml.repository import save_ml_build
from ml.scorer import compute_build_score, price_performance


def convert_build(build, enricher):

    cpu = build.get("Процессор")
    gpu = build.get("Видеокарта")

    ram = extract_ram_gb(build.get("Оперативная память"))
    ssd = extract_ssd_gb(build.get("SSD"))
    psu = extract_psu_watt(build.get("Блок питания"))
    price = extract_int(build.get("Цена"))

    cpu_score = float(enricher.cpu_score(cpu) or 0)
    gpu_score = float(enricher.gpu_score(gpu) or 0)

    total_score = compute_build_score(cpu_score, gpu_score, ram, ssd)

    result = {
        "cpu_score": cpu_score,
        "gpu_score": gpu_score,
        "ram_gb": ram,
        "ssd_gb": ssd,
        "psu_watt": psu,
        "price": price,
        "total_score": total_score,
        "price_perf": price_performance(total_score, price),
        "raw": build
    }

    save_ml_build(result)

    return result


def main():

    print("Loading Excel...")

    # менять тут, чтобы это давалось аргументом
    df = pd.read_excel("../parsers/compshop_builds.xlsx")

    print("Rows:", len(df))

    passmark = PassMarkScraper()
    enricher = Enricher(passmark)

    results = []

    for _, row in df.iterrows():
        build = row.to_dict()
        results.append(convert_build(build, enricher))

    print("Converted:", len(results))
    print("Sample:", results[0])


if __name__ == "__main__":
    main()