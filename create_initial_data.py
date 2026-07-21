import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from academy.models import Course, Application

# Create Admin User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@sensorika.uz', 'admin123')
    print("Superuser 'admin' created with password 'admin123'")

# Seed initial courses
if Course.objects.count() == 0:
    Course.objects.create(
        title="Sun'iy intellekt va Biznes",
        description="Biznes jarayonlarini AI yordamida avtomatlashtirish va samaradorlikni oshirish kuchi.",
        duration="3 oy",
        price="Bepul konsultatsiya",
        image_name="home1.webp"
    )
    Course.objects.create(
        title="Prompt Engineering & Automation",
        description="ChatGPT va neyrotarmoqlar orqali ish jarayonlarini 10x tezlashtirish.",
        duration="2 oy",
        price="Bepul konsultatsiya",
        image_name="home2.webp"
    )
    print("Initial courses seeded.")

print("Initial data setup complete.")
