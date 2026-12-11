import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
db = client["endurance_tracker"]

def list_gear():
    print("\nGear List:")
    for gear in db.gear.find():
        print(f"- {gear['type']}: {gear['brand']} {gear['model']} ({gear['total_km']} km)")


def list_activities():
    print("\nActivities:")
    for activity in db.activities.find().sort("date", -1):
        # Find and display the gear associated with the activity.
        gear = db.gear.find_one({"_id": activity["gear_id"]})
        gear_details = (
            f"{gear['brand']} {gear['model']}"
            if gear
            else "Unknown gear"
        )
        date = activity['date'].strftime("%Y-%m-%d")
        print(
            f"Date: {date}, Type: {activity['sport']}, "
            f"Route: {activity['route']}, "
            f"Distance: {activity['distance_km']} km, Gear: {gear_details}"
        )


def main():
    while True:
        print("\nEndurance Tracker Menu:")
        print("1. List Gear")
        print("2. List Activities")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            list_gear()
        elif choice == "2":
            list_activities()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")

main()