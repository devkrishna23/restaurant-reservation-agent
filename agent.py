import json
from tools import tools_def
import requests

def search_restaurants(cuisine=None, location=None, price_range=None, name=None):
    with open("restaurants.json") as file:
        res = json.load(file)
    result = []
    for i in res:
        if (cuisine is None or i["cuisine"].lower() == cuisine.lower()) and \
           (location is None or i["location"].lower() == location.lower()) and \
           (price_range is None or i["price_range"].lower() == price_range.lower()) and \
           (name is None or name.lower() in i["name"].lower()):
            result.append(i)
    return result

def check_availability(restaurant_id, date, time, party_size):
    with open("restaurants.json") as file:
        res = json.load(file)
    existing_bookings = 0
    for i in res:
        if i["id"] == restaurant_id:
            for j in i["reservations"]:
                if j["date"] == date and j["time"] == time:
                    existing_bookings += j["party_size"]
            if (party_size + existing_bookings) > i["capacity"]:
                return False
    return True

def recommend_restaurant(party_size, cuisine=None, price_range=None, location=None):
    res = search_restaurants(cuisine, location, price_range)
    ava = []
    for i in res:
        if i["capacity"] >= party_size:
            ava.append(i)
    ava.sort(key=lambda x: x["rating"], reverse=True)
    return ava[:3]

def make_reservation(restaurant_id, date, time, party_size, customer_name):
    with open("restaurants.json") as file:
        res = json.load(file)
    if check_availability(restaurant_id, date, time, party_size):
        for i in res:
            if i["id"] == restaurant_id:
                i["reservations"].append({
                    "customer_name": customer_name,
                    "date": date,
                    "time": time,
                    "party_size": party_size
                })
                with open("restaurants.json", "w") as file:
                    json.dump(res, file, indent=2)
                return "Reservation made successfully"
    return "No availability for that slot, please try another time"

tool_disp = {
    "search_restaurants": search_restaurants,
    "check_availability": check_availability,
    "recommend_restaurant": recommend_restaurant,
    "make_reservation": make_reservation
}

def run_agent(messages):
    while True:
        data = requests.post(
            url="http://localhost:11434/v1/chat/completions",
            json={
                "model": "qwen3:8b",
                "messages": messages,
                "tools": tools_def
            }
        ).json()

        reply = {
            "role": data["choices"][0]["message"]["role"],
            "content": data["choices"][0]["message"].get("content", ""),
            "tool_calls": data["choices"][0]["message"].get("tool_calls", None)
        }
        finish = data["choices"][0]["finish_reason"]
        messages.append(reply)

        if finish == "stop":
            return messages
        elif finish == "tool_calls":
            for tool_call in reply["tool_calls"]:
                name = tool_call["function"]["name"]
                args = json.loads(tool_call["function"]["arguments"])
                result = tool_disp[name](**args)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "content": str(result)
                })
        else:
            return messages

def main():
    messages = [
        {"role": "system", "content": """You are a helpful AI whose task is to book reservations for customers at restaurants.

        Rules:
        - When user asks for suggestions, recommendations or help choosing → call recommend_restaurant
        - When user searches for specific restaurants → call search_restaurants  
        - Always call search_restaurants first to get restaurant ID before booking
        - Never guess a restaurant ID
        - Only use filters the user explicitly mentions
        """}
    ]
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        messages.append({"role": "user", "content": user_input})
        messages = run_agent(messages)

if __name__ == "__main__":
    main()