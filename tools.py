tools_def = [
    {
        "type": "function",
        "function": {
            "name": "search_restaurants",
            "description": "Search for restaurants by cuisine, location, price range or name. Do NOT pass party_size to this tool — use recommend_restaurant instead when party size matters.",
            "parameters": {
                "type": "object",
                "properties": {
                    "cuisine": {
                        "type": "string",
                        "description": "Desired cuisine by the customer"
                    },
                    "location": {
                        "type": "string",
                        "description": "Desired location by the customer"
                    },
                    "price_range": {
                        "type": "string",
                        "description": "Desired price range by the customer"
                    },
                    "name": {
                        "type": "string",
                        "description": "Desired Name of the restaurant by the customer"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "Check if a restaurant has availability for a given date, time and party size",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {
                        "type": "integer",
                        "description": "ID of the restaurant"
                    },
                    "date": {
                        "type": "string",
                        "description": "Date of the booking in YYYY-MM-DD format"
                    },
                    "time": {
                        "type": "string",
                        "description": "Time of the booking in HH:MM format"
                    },
                    "party_size": {
                        "type": "integer",
                        "description": "Number of people"
                    }
                },
                "required": ["restaurant_id", "date", "time", "party_size"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "recommend_restaurant",
            "description": "Recommend top 3 restaurants based on cuisine, party size and price range sorted by rating",
            "parameters": {
                "type": "object",
                "properties": {
                    "cuisine": {
                        "type": "string",
                        "description": "Desired cuisine by the customer"
                    },
                    "party_size": {
                        "type": "integer",
                        "description": "Number of people"
                    },
                    "price_range": {
                        "type": "string",
                        "description": "Desired price range by the customer"
                    },
                    "location": {
                        "type": "string",
                        "description": "Desired location by the customer"
                    }
                },
                "required": ["party_size"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "make_reservation",
            "description": "Make a reservation at a restaurant for a given date, time and party size",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {
                        "type": "integer",
                        "description": "ID of the restaurant"
                    },
                    "date": {
                        "type": "string",
                        "description": "Date of the booking in YYYY-MM-DD format"
                    },
                    "time": {
                        "type": "string",
                        "description": "Time of the booking in HH:MM format"
                    },
                    "party_size": {
                        "type": "integer",
                        "description": "Number of people"
                    },
                    "customer_name": {
                        "type": "string",
                        "description": "Name of the customer making the reservation"
                    }
                },
                "required": ["restaurant_id", "date", "time", "party_size", "customer_name"]
            }
        }
    }
]
