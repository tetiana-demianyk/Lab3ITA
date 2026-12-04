from pathlib import Path
import re

s = Path("rozetka.html").read_text(encoding="utf-8")

matches = list(re.finditer(r'class="[^"]*old-price[^"]*"', s))

print("Знайдено елементів старої ціни:", len(matches))

for i, m in enumerate(matches[:5], 1):
    print(f"\n--- Фрагмент {i} ---")
    print(s[max(0, m.start()-300):m.end()+500])
