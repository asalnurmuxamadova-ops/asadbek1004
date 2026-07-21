import urllib.request

urls = [
    'http://127.0.0.1:8000/',
    'http://127.0.0.1:8000/about.html',
    'http://127.0.0.1:8000/services.html',
    'http://127.0.0.1:8000/faq.html',
    'http://127.0.0.1:8000/professions/',
    'http://127.0.0.1:8000/ai/',
    'http://127.0.0.1:8000/chatgpt/',
]

for url in urls:
    try:
        res = urllib.request.urlopen(url)
        print(f"URL: {url} -> Status: {res.status}")
    except Exception as e:
        print(f"URL: {url} -> ERROR: {e}")
