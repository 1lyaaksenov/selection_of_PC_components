import re


def extract_int(text):
    if not text:
        return 0
    return int(re.sub(r"[^\d]", "", str(text)) or 0)


def extract_ram_gb(text):
    if not text:
        return 0
    match = re.search(r"(\d+)\s*ГБ", text)
    return int(match.group(1)) if match else 0


def extract_ssd_gb(text):
    if not text:
        return 0
    match = re.search(r"(\d+)\s*ТБ", text)
    if match:
        return int(match.group(1)) * 1024

    match = re.search(r"(\d+)\s*ГБ", text)
    return int(match.group(1)) if match else 0


def extract_psu_watt(text):
    if not text:
        return 0
    match = re.search(r"(\d+)\s*Вт", text)
    return int(match.group(1)) if match else 0