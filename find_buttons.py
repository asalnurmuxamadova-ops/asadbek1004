import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open(r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\templates\index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

targets = [
    "Barcha Sohalar Va Kasblar",
    "Savol yoki taklifingiz bormi",
    "Bog'lanish",
    "Neyrotarmoqlar"
]

for idx, line in enumerate(lines, 1):
    for target in targets:
        if target.lower() in line.lower():
            print(f"Line {idx}: {line.strip()[:100]}")
