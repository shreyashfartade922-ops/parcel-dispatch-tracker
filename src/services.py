
from src.models import Parcel
from src.repository import ParcelRepository


class ParcelService:
    def __init__(self):
        self.repository = ParcelRepository()

    def register_parcel(self, parcel_id, sender, receiver):
        parcel = Parcel(
            parcel_id,
            sender,
            receiver
        )

        self.repository.add_parcel(parcel)
        return "Parcel registered successfully"

    def get_parcel(self, parcel_id):
        return self.repository.get_parcel(parcel_id)

    def get_all_parcels(self):
        return self.repository.get_all_parcels()

    def update_parcel_status(self, parcel_id, new_status):
        parcel = self.repository.get_parcel(parcel_id)

        if parcel is None:
            raise ValueError("Parcel not found")

        current_status = parcel[3]

        allowed_transitions = {
            "REGISTERED": ["QUEUED"],
            "QUEUED": ["DISPATCHED"],
            "DISPATCHED": ["DELIVERED"],
            "DELIVERED": []
        }

        if new_status not in Parcel.VALID_STATUSES:
            raise ValueError("Invalid parcel status")

        if new_status not in allowed_transitions[current_status]:
            raise ValueError("Invalid status transition")

        self.repository.update_status(parcel_id, new_status)

        return "Parcel status updated successfully"
