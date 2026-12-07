import os
import requests

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@AvengersDoomsdayAlertBD"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

response = requests.post(url, data={
    "chat_id": CHANNEL,
    "text": "🎬 Avengers Doomsday Alert Bot is online!"
})

print(response.text)
