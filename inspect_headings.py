import re

with open(r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\templates\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find section titles or headers
headings = re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>', content, re.DOTALL)
print("Headings found on index.html:")
for h in headings[:20]:
    clean_h = re.sub(r'<[^>]+>', '', h).strip()
    if clean_h:
        print("-", clean_h)
