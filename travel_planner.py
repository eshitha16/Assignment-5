# AI Travel Planner

knowledge_base = {

    "Goa": {
        "beaches": ["Baga Beach", "Calangute Beach", "Anjuna Beach"],
        "history": ["Fort Aguada"],
        "food": ["Goan Fish Curry", "Seafood"],
        "budget": 5000
    },

    "Jaipur": {
        "history": ["Amber Fort", "Hawa Mahal", "City Palace"],
        "food": ["Dal Baati Churma", "Ghewar"],
        "beaches": [],
        "budget": 4000
    },

    "Hyderabad": {
        "history": ["Charminar", "Golconda Fort"],
        "food": ["Hyderabadi Biryani", "Haleem"],
        "beaches": [],
        "budget": 3000
    },

    "Kerala": {
        "beaches": ["Kovalam Beach", "Varkala Beach"],
        "food": ["Appam", "Kerala Fish Curry"],
        "history": ["Mattancherry Palace"],
        "budget": 4500
    }
}


def travel_planner(destination, interest, budget):

    if destination not in knowledge_base:
        print("\nDestination not available in knowledge base.")
        return

    data = knowledge_base[destination]

    print("\n========== AI TRAVEL PLAN ==========")
    print("Destination:", destination)
    print("Interest:", interest)
    print("User Budget:", budget)

    print("\nRecommended Places:")

    if interest in data and len(data[interest]) > 0:
        for place in data[interest]:
            print("-", place)

    else:
        print("No specific recommendation found.")
        print("Showing popular attractions:")

        for category in ["history", "beaches"]:
            for place in data.get(category, []):
                print("-", place)

    print("\nRecommended Food:")

    for item in data["food"]:
        print("-", item)

    print("\nEstimated Trip Cost:", data["budget"])

    if budget >= data["budget"]:
        print("Budget Assessment: Budget is sufficient.")
    else:
        print("Budget Assessment: Budget is insufficient.")

    print("====================================")


# Main Program

print("Available Destinations:")
for city in knowledge_base:
    print("-", city)

destination = input("\nEnter Destination: ")
interest = input("Enter Interest (history/beaches): ").lower()
budget = int(input("Enter Budget: "))

travel_planner(destination, interest, budget)