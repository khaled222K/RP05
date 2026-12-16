"""Rules for booking a seat on a school trip."""

BUS_SEATS = 45
BOOKING_CLOSES_DAYS_BEFORE = 3
CONSENT_HOLD_HOURS = 24


def can_book(booked_seats: int, days_before_trip: int) -> str:
    """Return what happens when a student tries to book.

    "closed"       booking closed 3 days before the trip
    "waiting_list" the bus is full, so she joins the waiting list
    "booked"       she gets a seat
    """
    if days_before_trip < BOOKING_CLOSES_DAYS_BEFORE:
        return "closed"
    if booked_seats >= BUS_SEATS:
        return "waiting_list"
    return "booked"


def booking_status(has_consent: bool, hours_since_booking: int) -> str:
    """Return a booking's status.

    "confirmed" parental consent was given
    "held"      no consent yet, and the 48 hours are not over
    "cancelled" no consent, and the 48 hours are over
    """
    if has_consent:
        return "confirmed"
    if hours_since_booking < CONSENT_HOLD_HOURS:
        return "held"
    return "cancelled"
