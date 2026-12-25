"""BookIt — Dynamic Room Listing and Booking System for Hosts and Tourists.

Terminal application (AICT terminal project, COMSATS University Islamabad).
Hosts list rooms across Pakistani cities; tourists browse, search by city
and book, with 15% GST calculated automatically.

Rooms persist in data/rooms.json (created with sample rooms on first run).
"""
import json
from pathlib import Path

GST_RATE = 0.15
DATA_FILE = Path(__file__).parent / "data" / "rooms.json"

SAMPLE_ROOMS = [
    {"id": 1, "city": "Islamabad", "address": "F-7 Markaz, Islamabad", "rent": 8000, "booked": False},
    {"id": 2, "city": "Lahore", "address": "Gulberg III, Lahore", "rent": 6500, "booked": False},
    {"id": 3, "city": "Karachi", "address": "Clifton Block 5, Karachi", "rent": 9000, "booked": False},
    {"id": 4, "city": "Murree", "address": "Mall Road, Murree", "rent": 12000, "booked": False},
]


def load_rooms(path=DATA_FILE):
    if not path.exists():
        save_rooms(SAMPLE_ROOMS, path)
        return [dict(r) for r in SAMPLE_ROOMS]
    return json.loads(path.read_text(encoding="utf-8"))


def save_rooms(rooms, path=DATA_FILE):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rooms, indent=2), encoding="utf-8")


def booking_cost(rent_per_night, nights):
    """Return (subtotal, gst, total) for a booking."""
    subtotal = rent_per_night * nights
    gst = round(subtotal * GST_RATE)
    return subtotal, gst, subtotal + gst


def list_room(rooms, city, address, rent):
    room = {
        "id": max((r["id"] for r in rooms), default=0) + 1,
        "city": city.strip().title(),
        "address": address.strip(),
        "rent": rent,
        "booked": False,
    }
    rooms.append(room)
    return room


def search_rooms(rooms, city):
    return [r for r in rooms if not r["booked"] and r["city"].lower() == city.strip().lower()]


def available_rooms(rooms):
    return [r for r in rooms if not r["booked"]]


def book_room(rooms, room_id, nights):
    """Book a room; return (room, subtotal, gst, total) or None if invalid."""
    if nights <= 0:
        return None
    for room in rooms:
        if room["id"] == room_id and not room["booked"]:
            room["booked"] = True
            return (room,) + booking_cost(room["rent"], nights)
    return None


def show_rooms(rooms):
    if not rooms:
        print("No rooms available.")
        return
    for r in rooms:
        print(f"ID {r['id']}: {r['city']} — {r['address']} — Rs {r['rent']:,}/night")


def read_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a valid number.")


def host_menu(rooms):
    while True:
        print("\n--- Host Menu ---\n1. List a room\n2. Back")
        choice = read_int("Enter your choice: ")
        if choice == 1:
            city = input("City: ")
            address = input("Address: ")
            rent = read_int("Rent per night (Rs): ")
            if not city.strip() or not address.strip() or rent <= 0:
                print("Invalid details, room not listed.")
                continue
            room = list_room(rooms, city, address, rent)
            save_rooms(rooms)
            print(f"Room listed successfully with ID {room['id']}.")
        elif choice == 2:
            return
        else:
            print("Invalid choice.")


def tourist_menu(rooms):
    while True:
        print("\n--- Tourist Menu ---")
        print("1. View all available rooms\n2. Search rooms by city\n3. Book a room\n4. Back")
        choice = read_int("Enter your choice: ")
        if choice == 1:
            show_rooms(available_rooms(rooms))
        elif choice == 2:
            show_rooms(search_rooms(rooms, input("Enter city: ")))
        elif choice == 3:
            show_rooms(available_rooms(rooms))
            room_id = read_int("Enter room ID to book: ")
            nights = read_int("Number of nights: ")
            result = book_room(rooms, room_id, nights)
            if result is None:
                print("Booking failed: invalid room ID or nights.")
            else:
                room, subtotal, gst, total = result
                save_rooms(rooms)
                print(f"\nBooked: {room['address']} for {nights} night(s)")
                print(f"Rent: Rs {subtotal:,}  GST (15%): Rs {gst:,}  Total: Rs {total:,}")
        elif choice == 4:
            return
        else:
            print("Invalid choice.")


def main_menu():
    rooms = load_rooms()
    print("Welcome to BookIt — Room Listing and Booking System")
    while True:
        print("\n1. Host\n2. Tourist\n3. Exit")
        choice = read_int("Enter your choice: ")
        if choice == 1:
            host_menu(rooms)
        elif choice == 2:
            tourist_menu(rooms)
        elif choice == 3:
            print("Thank you for using BookIt. Goodbye!")
            return
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()
