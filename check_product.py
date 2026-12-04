from pathlib import Path

s = Path("rozetka.html").read_text(encoding="utf-8")

name = "Samsung Galaxy S26 FE"
positions = []
start = 0

while True:
    p = s.find(name, start)
    if p == -1:
        break
    positions.append(p)
    start = p + 1

print("Знайдено згадок назви:", len(positions))

for i, p in enumerate(positions, 1):
    print(f"\n--- Згадка {i} ---")
    print(s[max(0, p-500):p+2500])
