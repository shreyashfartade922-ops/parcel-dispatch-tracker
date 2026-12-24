
import unittest
import tempfile
import os

from src.models import Parcel
from src.repository import ParcelRepository


class TestParcelRepository(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        db_path = os.path.join(self.temp_dir.name, "test.db")
        self.repository = ParcelRepository(db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_parcel(self):
        parcel = Parcel("P101", "Asha", "Ravi")
        self.repository.add_parcel(parcel)

        result = self.repository.get_parcel("P101")
        self.assertIsNotNone(result)

    def test_get_all_parcels(self):
        self.repository.add_parcel(
            Parcel("P102", "Neha", "Amit")
        )
        self.repository.add_parcel(
            Parcel("P103", "Rohan", "Priya")
        )

        result = self.repository.get_all_parcels()
        self.assertEqual(len(result), 2)

    def test_update_status(self):
        parcel = Parcel("P104", "Anjali", "Karan")
        self.repository.add_parcel(parcel)

        result = self.repository.update_status(
            "P104", "QUEUED"
        )
        self.assertTrue(result)

    def test_parcel_not_found(self):
        result = self.repository.get_parcel("P999")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
