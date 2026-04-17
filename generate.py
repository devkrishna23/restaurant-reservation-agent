import json
import random

random.seed(42)

cuisines = ["Indian", "Chinese", "Italian", "Mexican", "Japanese", "Thai", "American", "Korean"]
locations = ["Anna Nagar", "T. Nagar", "Adyar", "Velachery", "Mylapore", "Nungambakkam", "OMR", "Egmore"]
names = ["The Grand", "Royal", "Golden", "Little", "Spice", "Urban", "Classic", "House of Flavor"]
price_ranges = ["budget", "mid-range", "premium"]

restaurants = []
for i in range(1, 76):
    cuisine = random.choice(cuisines)
    restaurants.append({
        "id": i,
        "name": f"{random.choice(names)} {cuisine}",
        "cuisine": cuisine,
        "location": random.choice(locations),
        "capacity": random.randint(20, 150),
        "price_range": random.choice(price_ranges),
        "rating": round(random.uniform(3.0, 5.0), 1),
        "reservations": []
    })

with open("restaurants.json", "w") as f:
    json.dump(restaurants, f, indent=2)

print(f"Generated {len(restaurants)} restaurants")