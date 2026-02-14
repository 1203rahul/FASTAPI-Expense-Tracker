import requests
import random

API = "http://127.0.0.1:8000"

titles = ["Coffee", "Lunch", "Gas", "Groceries", "Movie", "Book", "Gym", "Taxi", "Hotel", "Flight"]
categories = ["Food", "Transportation", "Entertainment", "Health", "Travel", "Shopping"]

for i in range(10):
    title = random.choice(titles)
    amount = round(random.uniform(5.0, 200.0), 2)
    category = random.choice(categories)
    response = requests.post(
        f"{API}/expenses",
        json={"title": title, "amount": amount, "category": category}
    )
    print(f"Added: {title} - {category} - ${amount} (Status: {response.status_code})")