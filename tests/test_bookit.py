import unittest

from bookit import available_rooms, book_room, booking_cost, list_room, search_rooms


def sample():
    return [
        {"id": 1, "city": "Islamabad", "address": "F-7", "rent": 8000, "booked": False},
        {"id": 2, "city": "Lahore", "address": "Gulberg", "rent": 6500, "booked": True},
    ]


class TestBookIt(unittest.TestCase):
    def test_gst_calculation(self):
        self.assertEqual(booking_cost(8000, 2), (16000, 2400, 18400))

    def test_list_room_assigns_next_id(self):
        rooms = sample()
        room = list_room(rooms, "karachi", "Clifton", 9000)
        self.assertEqual(room["id"], 3)
        self.assertEqual(room["city"], "Karachi")

    def test_search_excludes_booked(self):
        self.assertEqual(len(search_rooms(sample(), "islamabad")), 1)
        self.assertEqual(search_rooms(sample(), "Lahore"), [])

    def test_available_rooms(self):
        self.assertEqual([r["id"] for r in available_rooms(sample())], [1])

    def test_book_room(self):
        rooms = sample()
        result = book_room(rooms, 1, 3)
        self.assertEqual(result[1:], (24000, 3600, 27600))
        self.assertTrue(rooms[0]["booked"])
        self.assertIsNone(book_room(rooms, 1, 1))   # already booked
        self.assertIsNone(book_room(rooms, 99, 1))  # invalid id
        self.assertIsNone(book_room(rooms, 2, 0))   # invalid nights


if __name__ == "__main__":
    unittest.main()
