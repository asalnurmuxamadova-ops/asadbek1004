import re

template_path = r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\templates\index.html"

with open(template_path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix leading /uzcOZxc1JKwU.net/ and /xVtfFK4WQo4h.com/
content = re.sub(r'href="/(uzcOZxc1JKwU\.net/[^"]+)"', r'href="{% static \'\1\' %}"', content)
content = re.sub(r'href="/(xVtfFK4WQo4h\.com/[^"]+)"', r'href="{% static \'\1\' %}"', content)

# Fix relative images/moon.png references
content = content.replace('templates/academy/images/moon.png', "{% static 'images/moon.png' %}")

with open(template_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed font and asset paths in index.html.")
