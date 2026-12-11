import datetime
import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
db = client["endurance_tracker"]


def prompt_retired(prompt, default=None):
    while True:
        answer = input(prompt).strip().lower()
        if not answer and default is not None:
            return default
        if answer in ("yes", "y", "true", "1"):
            return True
        if answer in ("no", "n", "false", "0"):
            return False
        print("Invalid input. Please enter yes or no.")


# Gear

# List Gear
def list_gear():
    print("\nGear List:")
    for gear in db.gear.find():
        print(f"- {gear['type']}: {gear['brand']} {gear['model']} ({gear['total_km']} km) {'- Retired -' if gear.get('retired', False) else ''}")

# Add Gear
def add_gear():
    print("\nAdd New Gear:")
    gear_type = input("Enter gear type (bike, shoes): ")
    brand = input("Enter brand: ")
    model = input("Enter model: ")
    purchase_date = datetime.datetime.strptime(input("Enter purchase date (YYYY-MM-DD): "), "%Y-%m-%d")
    total_km = float(input("Enter total kilometers: "))
    retired = prompt_retired("Is the gear retired? (yes/no): ")

    gear = {
        "type": gear_type,
        "brand": brand,
        "model": model,
        "purchase_date": purchase_date,
        "total_km": total_km,
        "retired": retired
    }
    db.gear.insert_one(gear)
    print("Gear added successfully.")

# Update Gear
def update_gear():
    print("\nUpdate Gear:")
    gear_list = list(db.gear.find())
    for number, gear in enumerate(gear_list, start=1):
        print(f"{number}. {gear['type']}: {gear['brand']} {gear['model']} ({gear['total_km']} km) {'- Retired -' if gear.get('retired', False) else ''}")

    try:
        number = int(input("Enter the number of the gear to update: "))
        if number < 1 or number > len(gear_list):
            print("No gear with that number. Please try again.")
            return
        gear = gear_list[number - 1]

        print("Press Enter to keep the current value.")
        brand = input(f"Enter new brand (current: {gear['brand']}): ") or gear['brand']
        model = input(f"Enter new model (current: {gear['model']}): ") or gear['model']
        total_km = input(f"Enter new total kilometers (current: {gear['total_km']}): ") or gear['total_km']
        current_retired = gear.get("retired", False)
        if isinstance(current_retired, str):
            current_retired = current_retired.lower() in ("yes", "true", "1", "retired")
        retired = prompt_retired(
            f"Is the gear retired? (yes/no, current: {'yes' if current_retired else 'no'}): ",
            current_retired
        )

        db.gear.update_one({"_id": gear["_id"]}, {"$set": {
            "brand": brand,
            "model": model,
            "total_km": float(total_km),
            "retired": retired
        }})
        print("Gear updated successfully.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Delete Gear
def delete_gear():
    print("\nDelete Gear:")
    gear_list = list(db.gear.find())
    for number, gear in enumerate(gear_list, start=1):
        print(f"{number}. {gear['type']}: {gear['brand']} {gear['model']} ({gear['total_km']} km) {'- Retired -' if gear.get('retired', False) else ''}")

    try:
        number = int(input("Enter the number of the gear to delete: "))
        if number < 1 or number > len(gear_list):
            print("No gear with that number. Please try again.")
            return
        gear = gear_list[number - 1]

        confirm = input(f"Are you sure you want to delete {gear['brand']} {gear['model']}? (yes/no): ").strip().lower()
        if confirm in ("yes", "y"):
            db.gear.delete_one({"_id": gear["_id"]})
            print("Gear deleted successfully.")
        else:
            print("Deletion cancelled.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except Exception as e:
        print(f"An error occurred: {e}")



#Activities
def list_activities():
    print("\nActivities:")
    for activity in db.activities.find().sort("date", -1):
        # Find and display the gear associated with the activity.
        gear = db.gear.find_one({"_id": activity["gear_id"]})
        gear_details = (
            f"{gear['brand']} {gear['model']} {'- Retired -' if gear.get('retired', False) else ''}"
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
        print("3. Update Gear")
        print("4. Delete Gear")
        print("5. List Activities")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            list_gear()
        elif choice == "2":
            add_gear()
        elif choice == "3":
            update_gear()
        elif choice == "4":
            delete_gear()
        elif choice == "5":
            list_activities()
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please try again.")

main()