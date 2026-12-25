"""BookIt - Dynamic Room Listing and Booking System for Hosts and Tourists.

Terminal application (AICT terminal project, COMSATS University Islamabad).
Hosts list and remove rooms across Pakistani cities. Tourists browse, search,
book by date, view their bookings and cancel them. 15% GST is added automatically.

Data is saved in data/bookit.json (created on first run).
"""
import json
from datetime import date, timedelta
from pathlib import Path

GST_RATE = 0.15
MAX_NIGHTS = 30
MAX_RENT = 1_000_000
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "bookit.json"
OLD_FILE = DATA_DIR / "rooms.json"  # used by the previous version

SAMPLE_ROOMS = [
    {"id": 1, "city": "Islamabad", "address": "F-7 Markaz", "rent": 8000},
    {"id": 2, "city": "Lahore", "address": "Gulberg III", "rent": 6500},
    {"id": 3, "city": "Karachi", "address": "Clifton Block 5", "rent": 9000},
    {"id": 4, "city": "Murree", "address": "Mall Road", "rent": 12000},
]


# ---------- storage ----------
def load_data(path=DATA_FILE, old_path=OLD_FILE):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    rooms = SAMPLE_ROOMS
    if old_path.exists():  # bring over rooms listed with the previous version
        rooms = json.loads(old_path.read_text(encoding="utf-8"))
    data = {
        "rooms": [{k: r[k] for k in ("id", "city", "address", "rent")} for r in rooms],
        "bookings": [],
        "next_room_id": max((r["id"] for r in rooms), default=0) + 1,
        "next_booking_id": 1,
    }
    save_data(data, path)
    return data


def save_data(data, path=DATA_FILE):
    """Write to a temporary file first so a failed save keeps the old data."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    temp.replace(path)


# ---------- logic ----------
def booking_cost(rent, nights):
    subtotal = rent * nights
    gst = round(subtotal * GST_RATE)
    return subtotal, gst, subtotal + gst


def find_room(data, room_id):
    return next((r for r in data["rooms"] if r["id"] == room_id), None)


def is_free(data, room_id, check_in, check_out):
    """True if no booking overlaps the dates. Check-out day can be rebooked."""
    for b in data["bookings"]:
        if b["room_id"] == room_id:
            start = date.fromisoformat(b["check_in"])
            end = date.fromisoformat(b["check_out"])
            if check_in < end and start < check_out:
                return False
    return True


def add_room(data, city, address, rent):
    room = {"id": data["next_room_id"], "city": city.title(), "address": address, "rent": rent}
    data["rooms"].append(room)
    data["next_room_id"] += 1
    return room


def has_upcoming_booking(data, room_id):
    today = date.today().isoformat()
    return any(b["room_id"] == room_id and b["check_out"] > today for b in data["bookings"])


def create_booking(data, room, name, phone, check_in, nights):
    """Return the new booking, or None if the room is taken on those dates."""
    check_out = check_in + timedelta(days=nights)
    if not is_free(data, room["id"], check_in, check_out):
        return None
    subtotal, gst, total = booking_cost(room["rent"], nights)
    booking = {
        "id": data["next_booking_id"],
        "room_id": room["id"],
        "address": f"{room['address']}, {room['city']}",
        "name": name,
        "phone": phone,
        "check_in": check_in.isoformat(),
        "check_out": check_out.isoformat(),
        "nights": nights,
        "subtotal": subtotal,
        "gst": gst,
        "total": total,
    }
    data["bookings"].append(booking)
    data["next_booking_id"] += 1
    return booking


# ---------- input ----------
def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This cannot be empty.")


def read_city():
    while True:
        city = read_text("City: ")
        if all(c.isalpha() or c in " .-" for c in city):
            return city
        print("A city name can only contain letters.")


def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt).strip())
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Please enter a number from {low} to {high}.")


def read_phone():
    while True:
        phone = input("Phone (11 digits, e.g. 03001234567): ").strip()
        if len(phone) == 11 and phone.startswith("03") and all(c in "0123456789" for c in phone):
            return phone
        print("Invalid phone number.")


def read_date(prompt):
    while True:
        try:
            value = date.fromisoformat(input(prompt).strip())
            if date.today() <= value <= date.today() + timedelta(days=365):
                return value
            print("Choose a date from today up to one year ahead.")
        except ValueError:
            print("Use the format YYYY-MM-DD.")


# ---------- screens ----------
def show_rooms(rooms):
    if not rooms:
        print("No rooms found.")
        return
    print(f"\n{'ID':<5}{'City':<15}{'Rent/night':<14}Address")
    for r in rooms:
        print(f"{r['id']:<5}{r['city']:<15}Rs {r['rent']:<11,}{r['address']}")


def show_receipt(b):
    print(f"\n----- Booking #{b['id']} -----")
    print(f"Guest    : {b['name']} ({b['phone']})")
    print(f"Room     : {b['address']}")
    print(f"Stay     : {b['check_in']} to {b['check_out']} ({b['nights']} night(s))")
    print(f"Rent     : Rs {b['subtotal']:,}")
    print(f"GST (15%): Rs {b['gst']:,}")
    print(f"Total    : Rs {b['total']:,}")


def search(data):
    city = read_text("City: ").lower()
    limit = read_int("Maximum rent per night (0 = any): ", 0, MAX_RENT)
    found = [r for r in data["rooms"]
             if r["city"].lower() == city and (limit == 0 or r["rent"] <= limit)]
    show_rooms(sorted(found, key=lambda r: r["rent"]))


def book(data):
    show_rooms(data["rooms"])
    room = find_room(data, read_int("Room ID (0 = back): ", 0, 10**9))
    if room is None:
        print("No room selected.")
        return
    check_in = read_date("Check-in date (YYYY-MM-DD): ")
    nights = read_int(f"Number of nights (1-{MAX_NIGHTS}): ", 1, MAX_NIGHTS)
    if not is_free(data, room["id"], check_in, check_in + timedelta(days=nights)):
        print("Sorry, this room is already booked for some of those dates.")
        return
    total = booking_cost(room["rent"], nights)[2]
    print(f"Total including GST: Rs {total:,}")
    name = read_text("Your name: ")
    phone = read_phone()
    if input("Confirm booking? (y/n): ").strip().lower() != "y":
        print("Booking not made.")
        return
    booking = create_booking(data, room, name, phone, check_in, nights)
    save_data(data)
    show_receipt(booking)


def my_bookings(data):
    phone = read_phone()
    mine = [b for b in data["bookings"] if b["phone"] == phone]
    if not mine:
        print("No bookings found.")
    for b in mine:
        show_receipt(b)


def cancel_booking(data):
    booking_id = read_int("Booking number: ", 1, 10**9)
    phone = read_phone()
    for b in data["bookings"]:
        if b["id"] == booking_id and b["phone"] == phone:
            if date.fromisoformat(b["check_in"]) <= date.today():
                print("A stay that has started cannot be cancelled.")
            elif input("Cancel this booking? (y/n): ").strip().lower() == "y":
                data["bookings"].remove(b)
                save_data(data)
                print("Booking cancelled.")
            return
    print("Booking not found.")


def list_new_room(data):
    city = read_city()
    address = read_text("Address: ")
    rent = read_int("Rent per night (Rs): ", 1, MAX_RENT)
    room = add_room(data, city, address, rent)
    save_data(data)
    print(f"Room listed with ID {room['id']}.")


def remove_room(data):
    show_rooms(data["rooms"])
    room = find_room(data, read_int("Room ID to remove (0 = back): ", 0, 10**9))
    if room is None:
        print("No room selected.")
    elif has_upcoming_booking(data, room["id"]):
        print("This room has current or upcoming bookings.")
    elif input("Remove this room? (y/n): ").strip().lower() == "y":
        data["rooms"].remove(room)
        save_data(data)
        print("Room removed.")


# ---------- menus ----------
def menu(title, options, data):
    """Show options until the user chooses the last entry (Back / Exit)."""
    while True:
        print(f"\n--- {title} ---")
        for number, (label, _) in enumerate(options, 1):
            print(f"{number}. {label}")
        action = options[read_int("Enter your choice: ", 1, len(options)) - 1][1]
        if action is None:
            return
        action(data)


def host_menu(data):
    menu("Host Menu", [
        ("List a room", list_new_room),
        ("View all rooms", lambda d: show_rooms(d["rooms"])),
        ("Remove a room", remove_room),
        ("Back", None),
    ], data)


def tourist_menu(data):
    menu("Tourist Menu", [
        ("View all rooms", lambda d: show_rooms(d["rooms"])),
        ("Search by city", search),
        ("Book a room", book),
        ("My bookings", my_bookings),
        ("Cancel a booking", cancel_booking),
        ("Back", None),
    ], data)


def main():
    try:
        data = load_data()
        print("Welcome to BookIt - Room Listing and Booking System")
        menu("Main Menu", [("Host", host_menu), ("Tourist", tourist_menu), ("Exit", None)], data)
    except (json.JSONDecodeError, KeyError) as error:
        print(f"The data file is damaged ({error}). Fix or delete it in: {DATA_DIR}")
        return
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thank you for using BookIt. Goodbye!")


if __name__ == "__main__":
    main()
