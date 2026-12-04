from pathlib import Path
import re
import json
import csv
import html

# Читаємо збережену сторінку Rozetka
source = Path("rozetka.html").read_text(encoding="utf-8")

# Знаходимо структурований список товарів JSON-LD
match = re.search(
    r'<script[^>]*data-seo="ItemList"[^>]*>(.*?)</script>',
    source,
    re.DOTALL
)

if not match:
    print("Помилка: список товарів не знайдено.")
    raise SystemExit

data = json.loads(match.group(1))
products = data.get("itemListElement", [])

# Збираємо старі ціни з HTML-карток
old_prices = {}

title_pattern = re.compile(
    r'<a\b[^>]*class="[^"]*\btile-title\b[^"]*"[^>]*>.*?</a>',
    re.DOTALL
)

title_matches = list(title_pattern.finditer(source))

for i, item in enumerate(title_matches):
    tag = item.group(0)

    href_match = re.search(r'href="([^"]+)"', tag)
    if not href_match:
        continue

    url = html.unescape(href_match.group(1))

    # Межі поточної картки
    end = title_matches[i + 1].start() if i + 1 < len(title_matches) else len(source)
    card = source[item.end():end]

    old_match = re.search(
        r'class="[^"]*\bold-price\b[^"]*"[^>]*>(.*?)</(?:div|span)>',
        card,
        re.DOTALL
    )

    if old_match:
        price_text = re.sub(r"<[^>]+>", " ", old_match.group(1))
        price_text = html.unescape(price_text).replace("\xa0", " ")
        digits = re.sub(r"\D", "", price_text)

        if digits:
            old_prices[url] = int(digits)

# Формуємо таблицю
rows = []

for entry in products:
    product = entry.get("item", {})

    name = product.get("name", "")
    brand = product.get("brand", {})
    brand_name = brand.get("name", "") if isinstance(brand, dict) else str(brand)

    offers = product.get("offers", {})
    price = offers.get("price", "") if isinstance(offers, dict) else ""

    url = product.get("url", "")

    # Визначаємо обсяг пам'яті
    memory_match = re.search(r'\d+\s*/\s*\d+\s*(?:GB|TB)', name, re.I)

    if not memory_match:
        memory_match = re.search(r'\d+\s*(?:GB|TB)', name, re.I)

    memory = memory_match.group(0) if memory_match else "Не вказано"

    rows.append({
        "Бренд": brand_name,
        "Модель": name,
        "Ціна зі знижкою, грн": price,
        "Стара ціна, грн": old_prices.get(url, ""),
        "Обсяг пам'яті": memory,
        "Посилання": url
    })

# Зберігаємо CSV
columns = [
    "Бренд",
    "Модель",
    "Ціна зі знижкою, грн",
    "Стара ціна, грн",
    "Обсяг пам'яті",
    "Посилання"
]

with open("smartphones.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

found = sum(1 for row in rows if row["Стара ціна, грн"] != "")

print("\nЗБІР ДАНИХ ЗАВЕРШЕНО!")
print("Кількість товарів:", len(rows))
print("Знайдено старих цін:", found)
print("Без старої ціни:", len(rows) - found)
print("Файл: smartphones.csv")

print("\nПЕРШІ 10 ТОВАРІВ:")
print("-" * 50)

for row in rows[:10]:
    print("Бренд:", row["Бренд"])
    print("Модель:", row["Модель"])
    print("Ціна:", row["Ціна зі знижкою, грн"])
    print("Стара ціна:", row["Стара ціна, грн"] or "Не знайдена")
    print("Пам'ять:", row["Обсяг пам'яті"])
    print("-" * 50)
