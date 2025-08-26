import time
import random
from evpn import ExpressVpnApi

while True:
    with ExpressVpnApi() as api:
        # locations = api.locations
        locations = [loc for loc in api.locations if loc["country_code"] == "US"]
        loc = random.choice(locations)  # Choose a random location from all available
        api.connect(loc["id"])
        print(f"Connected to: {loc['name']}")
        time.sleep(25)
        api.disconnect()