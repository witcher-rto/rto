
import requests
import time

TOKEN = "6ohidMf2qNfQEVmKK1ZsN278yPspruaZvtU0EDIXioBADqd1ZjxT2oYlAGbH"
URL = "https://mpari-seva.online/"

API = "https://api.t.ly/api/v1/link/shorten"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

links = []

for i in range(1, 26):
    try:
        response = requests.post(
            API,
            headers=headers,
            json={"long_url": URL},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()

            # Use ONLY the URL returned by T.LY
            short_url = data.get("short_url")

            if short_url:
                links.append(short_url)
                print(f"[{i}/25] {short_url}")
            else:
                print(f"[{i}/25] No short_url returned")

        else:
            print(f"[{i}/25] API ERROR: {response.status_code}")
            print(response.text)

    except requests.RequestException as e:
        print(f"[{i}/25] ERROR: {e}")

    time.sleep(0.5)

with open("tly_links.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(links))

print(f"\nCreated by T.LY: {len(links)}")
print("Saved in tly_links.txt")
