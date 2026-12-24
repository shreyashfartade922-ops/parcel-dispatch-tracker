
class Sender:
    def __init__(self, sender_id, name):
        if not name or not name.strip():
            raise ValueError("Sender name cannot be empty")

        self.sender_id = sender_id
        self.name = name.strip()


class Receiver:
    def __init__(self, receiver_id, name):
        if not name or not name.strip():
            raise ValueError("Receiver name cannot be empty")

        self.receiver_id = receiver_id
        self.name = name.strip()


class Parcel:
    VALID_STATUSES = [
        "REGISTERED",
        "QUEUED",
        "DISPATCHED",
        "DELIVERED"
    ]

    def __init__(self, parcel_id, sender, receiver,
                 status="REGISTERED"):

        if not parcel_id or not parcel_id.strip():
            raise ValueError("Parcel ID cannot be empty")

        if not sender or not sender.strip():
            raise ValueError("Sender cannot be empty")

        if not receiver or not receiver.strip():
            raise ValueError("Receiver cannot be empty")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid parcel status")

        self.parcel_id = parcel_id.strip()
        self.sender = sender.strip()
        self.receiver = receiver.strip()
        self.status = status


class TrackingEvent:
    def __init__(self, event_id, parcel_id, status):
        if not parcel_id or not parcel_id.strip():
            raise ValueError("Parcel ID cannot be empty")

        if status not in Parcel.VALID_STATUSES:
            raise ValueError("Invalid tracking status")

        self.event_id = event_id
        self.parcel_id = parcel_id.strip()
        self.status = status
