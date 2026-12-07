
# AI-assisted (ChatGPT), checked and tested by me.
import math


class InvalidStatusError(Exception):
    """Raised when an invalid parcel status change is attempted."""
    pass


class Parcel:
    def __init__(self, parcel_id, sender, destination, weight_kg):
        # Validate parcel ID
        if (
            not isinstance(parcel_id, str)
            or len(parcel_id) != 7
            or not parcel_id.startswith("VPS")
            or not parcel_id[3:].isdigit()
        ):
            raise ValueError("Parcel ID must be VPS followed by exactly 4 digits")

        # Validate sender
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        # Validate destination
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        # Validate weight
        if (
            isinstance(weight_kg, bool)
            or not isinstance(weight_kg, (int, float))
            or not 0 < weight_kg <= 30
        ):
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Round weight up to the next whole kg, minimum 1 kg."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Calculate parcel charge in subclasses."""
        raise NotImplementedError("Subclasses must implement charge()")

    def advance(self):
        """Move parcel to the next delivery status."""
        allowed_transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED",
        }

        if self.status not in allowed_transitions:
            raise InvalidStatusError(
                f"Cannot advance parcel from status {self.status}"
            )

        self.status = allowed_transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark parcel as returned when allowed."""
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(
                f"Cannot return parcel from status {self.status}"
            )

        self.status = "RETURNED"
        self.history.append("RETURNED")

    def to_dict(self):
        """Return parcel details as a dictionary."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"'{self.parcel_id}', '{self.destination}', "
            f"{self.weight_kg} kg, {self.status})"
        )


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + (20 * self.billable_kg())


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + (30 * self.billable_kg())


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


# AI-assisted (ChatGPT), checked and tested by me.
def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create the correct parcel subclass based on service."""
    parcel_classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel,
    }

    if isinstance(service, str):
        service_name = service.strip().lower()
    else:
        service_name = str(service).strip().lower()

    if service_name not in parcel_classes:
        raise ValueError(f"Unknown service: {service}")

    parcel_class = parcel_classes[service_name]
    return parcel_class(parcel_id, sender, destination, weight_kg)


class Hub:
    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        """Add a parcel to the hub."""
        if parcel.parcel_id in self.parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")

        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        """Find a parcel by ID or return None."""
        return self.parcels.get(parcel_id)

    def parcels_for(self, destination):
        """Return parcels for a destination in insertion order."""
        return [
            parcel
            for parcel in self.parcels.values()
            if parcel.destination == destination
        ]

    def count_by_status(self):
        """Count parcels grouped by their current status."""
        counts = {}

        for parcel in self.parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1

        return counts

    def total_revenue(self):
        """Calculate revenue excluding returned parcels."""
        return sum(
            parcel.charge()
            for parcel in self.parcels.values()
            if parcel.status != "RETURNED"
        )

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())
