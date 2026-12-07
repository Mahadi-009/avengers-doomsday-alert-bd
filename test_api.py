import requests

url = "https://www.api.cineplexbd.com/coming-soon"

try:
    r = requests.get(url, timeout=20)
    print("Status:", r.status_code)
    print("Response:", r.text[:2000])
except Exception as e:
    print("Error:", e)
