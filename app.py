import datetime
import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
db = client["endurance_tracker"]


# Gear
def list_gear():
    print("\nGear List:")
    for gear in db.gear.find():
        print(f"- {gear['type']}: {gear['brand']} {gear['model']} ({gear['total_km']} km)")


def add_gear():
    print("\nAdd New Gear:")
    gear_type = input("Enter gear type (bike, shoes): ")
    brand = input("Enter brand: ")
    model = input("Enter model: ")
    purchase_date = datetime.datetime.strptime(input("Enter purchase date (YYYY-MM-DD): "), "%Y-%m-%d")
    total_km = float(input("Enter total kilometers: "))
    status = "retired" if input("Is the gear retired? (yes/no): ").lower() == "yes" else "active"

    gear = {
        "type": gear_type,
        "brand": brand,
        "model": model,
        "purchase_date": purchase_date,
        "total_km": total_km,
        "status": status
    }
    db.gear.insert_one(gear)
    print("Gear added successfully.")



#Activities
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
        print("2. Add Gear")
        print("3. List Activities")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            list_gear()
        elif choice == "2":
            add_gear()
        elif choice == "3":
            list_activities()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

main()