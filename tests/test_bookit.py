import unittest
from datetime import date

from bookit import add_room, booking_cost, create_booking, is_free


def sample():
    return {
        "rooms": [{"id": 1, "city": "Islamabad", "address": "F-7", "rent": 8000}],
        "bookings": [],
        "next_room_id": 2,
        "next_booking_id": 1,
    }


class TestBookIt(unittest.TestCase):
    def test_gst_calculation(self):
        self.assertEqual(booking_cost(8000, 2), (16000, 2400, 18400))

    def test_add_room(self):
        data = sample()
        room = add_room(data, "karachi", "Clifton", 9000)
        self.assertEqual((room["id"], room["city"]), (2, "Karachi"))

    def test_booking_and_overlap(self):
        data = sample()
        room = data["rooms"][0]
        booking = create_booking(data, room, "Ali", "03001234567", date(2027, 1, 10), 3)
        self.assertEqual(booking["check_out"], "2027-01-13")
        self.assertEqual(booking["total"], 27600)
        # overlapping dates are refused, check-out day can be rebooked
        self.assertIsNone(create_booking(data, room, "Sara", "03007654321", date(2027, 1, 12), 2))
        self.assertTrue(is_free(data, 1, date(2027, 1, 13), date(2027, 1, 15)))


if __name__ == "__main__":
    unittest.main()
