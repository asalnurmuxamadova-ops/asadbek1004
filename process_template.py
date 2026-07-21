import re

input_path = r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\extracted\AhKfYLdVy4fK.academy\index.html"
output_path = r"C:\Users\Asadbek\Desktop\sensorika.uz.lohiya\templates\index.html"

with open(input_path, "r", encoding="utf-8") as f:
    content = f.read()

# Add {% load static %} at the top
content = "{% load static %}\n" + content

# Replace templates/academy/
def replace_academy_src(match):
    path = match.group(1)
    return f'src="{{% static \'{path}\' %}}"'

def replace_academy_href(match):
    path = match.group(1)
    return f'href="{{% static \'{path}\' %}}"'

content = re.sub(r'src=["\']templates/academy/([^"\']+)["\']', replace_academy_src, content)
content = re.sub(r'href=["\']templates/academy/([^"\']+)["\']', replace_academy_href, content)

# Replace engine/
def replace_engine_src(match):
    path = match.group(1)
    return f'src="{{% static \'engine/{path}\' %}}"'

def replace_engine_href(match):
    path = match.group(1)
    return f'href="{{% static \'engine/{path}\' %}}"'

content = re.sub(r'src=["\']engine/([^"\']+)["\']', replace_engine_src, content)
content = re.sub(r'href=["\']engine/([^"\']+)["\']', replace_engine_href, content)

# Replace absolute links
content = content.replace("https://AhKfYLdVy4fK.academy/", "/")

# Form CSRF & action
content = content.replace('<form action="" method="post" autocomplete="off">', '<form id="leadForm" action="/apply/" method="post" autocomplete="off">\n            {% csrf_token %}')

# AJAX URL in modal JS
content = content.replace("url: '/engine/lapsedev/phone/ajax.php'", "url: '/apply/'")

with open(output_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed index.html template successfully.")
