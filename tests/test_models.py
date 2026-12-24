
import unittest

from src.models import Parcel, Sender, Receiver, TrackingEvent


class TestModels(unittest.TestCase):

    def test_create_parcel(self):
        parcel = Parcel("P101", "Asha", "Ravi")

        self.assertEqual(parcel.parcel_id, "P101")
        self.assertEqual(parcel.status, "REGISTERED")

    def test_empty_parcel_id(self):
        with self.assertRaises(ValueError):
            Parcel("", "Asha", "Ravi")

    def test_empty_sender(self):
        with self.assertRaises(ValueError):
            Parcel("P101", "", "Ravi")

    def test_empty_receiver(self):
        with self.assertRaises(ValueError):
            Parcel("P101", "Asha", "")

    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            Parcel("P101", "Asha", "Ravi", "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
