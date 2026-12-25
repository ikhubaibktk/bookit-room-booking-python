# BookIt — Room Listing & Booking System (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-11191B?style=flat-square&logo=python&logoColor=00D9A0)
![Tests](https://img.shields.io/badge/Tests-3%20passing-11191B?style=flat-square&logoColor=00D9A0)

A terminal-based room listing and booking system for hosts and tourists across Pakistani cities — list rooms, search by city, and book with automatic 15% GST calculation.

**Highlights**

- **Hosts** list and remove rooms (city, address, rent per night)
- **Tourists** view rooms, search by city, book by check-in date, view and cancel their bookings
- Date-overlap protection: a room cannot be double-booked; check-out day can be rebooked
- Transparent pricing: rent + 15% GST = total, with a printed receipt
- Data persists in `data/bookit.json` with atomic saves (sample rooms in Islamabad, Lahore, Karachi and Murree included)
- Input validation for dates, phone numbers, rent and night limits
- 3 automated unit tests

## Run it

```bash
python bookit.py
```

No dependencies — Python 3.8+ standard library only.

## How it works

| Function | Purpose |
|---|---|
| `main()` / `menu()` | Main flow and reusable menu runner |
| `host_menu()` / `add_room()` / `remove_room()` | Host options |
| `tourist_menu()` / `search()` | Tourist options and city search |
| `create_booking()` / `is_free()` | Date-based booking with overlap protection |
| `booking_cost()` | Rent + 15% GST calculation |
| `load_data()` / `save_data()` | Atomic JSON persistence in `data/bookit.json` |

Concepts applied: functions, conditionals, loops, strings, lists of dictionaries, JSON file handling.

## Tests

```bash
python -m unittest discover -s tests
```

## About

AICT terminal project at COMSATS University Islamabad, by **Muhammad Khubaib** and **Syeda Sehrish Fatima**. This repository is a cleaned-up, tested version of the original submission, with date-based bookings, cancellation, JSON persistence and validation added.

## Author

**Muhammad Khubaib** — Software Engineering student, COMSATS University Islamabad.
[GitHub](https://github.com/ikhubaibktk) · [LinkedIn](https://www.linkedin.com/in/ikhubaibktk/)
