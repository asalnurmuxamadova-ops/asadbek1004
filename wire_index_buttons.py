import re

file_path = r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\templates\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Bog'lanish button -> modal trigger
content = content.replace(
    '<a href="/index.php?do=feedback" class="cmn--btn">',
    '<a href="#" class="cmn--btn" data-bs-toggle="modal" data-bs-target="#modal-phone">'
)

# 2. Barcha sohalar va kasblar bo'yicha button -> modal trigger / professions link
content = content.replace(
    '<a href="studies-2.html" class="cmn--btn">',
    '<a href="/professions/" class="cmn--btn">'
)

# 3. Neyrotarmoqlar button -> /ai/
content = content.replace(
    '<a href="/ai/" class="cmn--btn wow fadeInUp" data-wow-duration="2.6">',
    '<a href="/ai/" class="cmn--btn wow fadeInUp" data-wow-duration="2.6">'
)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Index buttons updated successfully.")
