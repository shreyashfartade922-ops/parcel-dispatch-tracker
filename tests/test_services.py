
import unittest
import tempfile
import os

from src.services import ParcelService
from src.repository import ParcelRepository


class TestParcelService(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        db_path = os.path.join(self.temp_dir.name, "test.db")

        self.service = ParcelService.__new__(ParcelService)
        self.service.repository = ParcelRepository(db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_register_parcel(self):
        result = self.service.register_parcel(
            "P101", "Asha", "Ravi"
        )
        self.assertEqual(result, "Parcel registered successfully")

    def test_get_parcel(self):
        self.service.register_parcel("P102", "Neha", "Amit")
        parcel = self.service.get_parcel("P102")

        self.assertIsNotNone(parcel)
        self.assertEqual(parcel[0], "P102")

    def test_update_status(self):
        self.service.register_parcel("P103", "Rohan", "Priya")

        result = self.service.update_parcel_status(
            "P103", "QUEUED"
        )

        self.assertEqual(
            result, "Parcel status updated successfully"
        )

    def test_invalid_status_transition(self):
        self.service.register_parcel("P104", "Anjali", "Karan")

        with self.assertRaises(ValueError):
            self.service.update_parcel_status(
                "P104", "DELIVERED"
            )


if __name__ == "__main__":
    unittest.main()
