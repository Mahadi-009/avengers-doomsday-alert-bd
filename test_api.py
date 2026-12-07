import requests

url = "https://cineplex-ticket-api.cineplexbd.com"

try:
    response = requests.get(url, timeout=20)

    print("Status:", response.status_code)
    print("Cloudflare:", response.headers.get("cf-mitigated", "No challenge header"))
    print("Response:", response.text[:500])

except Exception as error:
    print("Connection failed:", error)
