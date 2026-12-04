from pathlib import Path
import re
from html import unescape

file = Path("rozetka.html")

if not file.exists():
    print("Файл rozetka.html не знайдено!")
    print("Перевір, чи зберегла його саме в D:\\lab3_ITA")
else:
    html = file.read_text(encoding="utf-8", errors="ignore")

    print("Файл знайдено!")
    print("Розмір:", round(len(html) / 1024, 2), "КБ")

    title = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    print("\nНАЗВА СТОРІНКИ:")
    print(unescape(title.group(1).strip()) if title else "Не знайдено")

    for word in ["Мобільний телефон", "грн", "Samsung", "Apple", "Xiaomi"]:
        print(f"\n{word}: {html.count(word)} входжень")

    matches = list(re.finditer("Мобільний телефон", html, re.I))

    print("\nПРИКЛАДИ ЗНАЙДЕНИХ ФРАГМЕНТІВ:")
    for match in matches[:5]:
        start = max(0, match.start() - 300)
        end = min(len(html), match.end() + 700)
        print("\n", unescape(html[start:end])[:1000])
