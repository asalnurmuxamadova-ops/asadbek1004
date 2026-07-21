import urllib.request
import urllib.parse
import http.cookiejar
import re

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# 1. Fetch homepage to get CSRF token
response = opener.open('http://127.0.0.1:8000/')
html = response.read().decode('utf-8')
match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)

if match:
    csrf_token = match.group(1)
    print("Found CSRF Token:", csrf_token[:10] + "...")
    
    # 2. Submit application form
    data = urllib.parse.urlencode({
        'phone': '901234567',
        'csrfmiddlewaretoken': csrf_token
    }).encode('utf-8')
    
    req = urllib.request.Request(
        'http://127.0.0.1:8000/apply/',
        data=data,
        headers={'Referer': 'http://127.0.0.1:8000/'}
    )
    
    res = opener.open(req)
    print("Response Status Code:", res.status)
    print("Response Body:", res.read().decode('utf-8'))
else:
    print("CSRF token not found in homepage HTML")
