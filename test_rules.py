import pytest

from rules import booking_status, can_book

# ------------------------------------------------------------
# YOUR TEST CASES
# Each line is one test case (see 2.2 in the workbook).
# Write the inputs, then the expected result, then # and the case ID.
# Add TC1-TC2 to LIMIT_CASES and TC3-TC4 to SPECIAL_CASES.
# ------------------------------------------------------------

# can_book(booked_seats, days_before_trip)  ->  "booked", "waiting_list" or "closed"
LIMIT_CASES = [
    (20, 10, "booked"),  # example: normal booking
    (44, 10, "booked"),  # TC1 edge: 44 booked, the last seat is still free
    (45, 10, "waiting_list"),  # TC2 just past: 45 booked, the bus is full
]

# booking_status(has_consent, hours_since_booking)  ->  "confirmed", "held" or "cancelled"
SPECIAL_CASES = [
    (True, 5, "confirmed"),  # example: consent given
    (False, 47, "held"),  # TC3 just before: no consent after 47 hours
    (False, 48, "cancelled"),  # TC4 exactly at: no consent after 48 hours
]


# Don't change anything below this line.


@pytest.mark.parametrize("booked_seats, days_before_trip, expected", LIMIT_CASES)
def test_limits(booked_seats: int, days_before_trip: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_book(booked_seats, days_before_trip)
    # Assert
    assert result == expected


@pytest.mark.parametrize("has_consent, hours_since_booking, expected", SPECIAL_CASES)
def test_special_rule(has_consent: bool, hours_since_booking: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = booking_status(has_consent, hours_since_booking)
    # Assert
    assert result == expected
