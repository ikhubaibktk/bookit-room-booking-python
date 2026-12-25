# BookIt — Room Listing & Booking System (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-11191B?style=flat-square&logo=python&logoColor=00D9A0)
![Tests](https://img.shields.io/badge/Tests-5%20passing-11191B?style=flat-square&logoColor=00D9A0)

A terminal-based room listing and booking system for hosts and tourists across Pakistani cities — list rooms, search by city, and book with automatic 15% GST calculation.

**Highlights**

- **Hosts** list rooms with city, address and rent per night
- **Tourists** view all available rooms, search by city, and book for any number of nights
- Transparent pricing: rent + 15% GST = total, shown before confirmation
- Rooms persist in `data/rooms.json` (sample rooms in Islamabad, Lahore, Karachi and Murree included)
- Input validation for invalid IDs, night counts and menu choices
- 5 automated unit tests

## Run it

```bash
python bookit.py
```

No dependencies — Python 3.8+ standard library only.

## How it works

| Function | Purpose |
|---|---|
| `main_menu()` | Main flow and user-type selection (Host / Tourist) |
| `host_menu()` / `list_room()` | Host options; adds a room with the next ID |
| `tourist_menu()` | Tourist options |
| `available_rooms()` / `search_rooms()` | Unbooked rooms, optionally filtered by city |
| `book_room()` / `booking_cost()` | Booking with rent + 15% GST calculation |
| `load_rooms()` / `save_rooms()` | JSON persistence in `data/rooms.json` |

Concepts applied: functions, conditionals, loops, strings, lists of dictionaries, JSON file handling.

## Tests

```bash
python -m unittest discover -s tests
```

## About

AICT terminal project at COMSATS University Islamabad, by **Muhammad Khubaib** and **Syeda Sehrish Fatima**. This repository is a cleaned-up, tested version of the original submission, with JSON persistence and validation added.

## Author

**Muhammad Khubaib** — Software Engineering student, COMSATS University Islamabad.
[GitHub](https://github.com/ikhubaibktk) · [LinkedIn](https://www.linkedin.com/in/ikhubaibktk/)
