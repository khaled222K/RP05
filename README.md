<p align="center">
  <img src="docs/images/banner.png" alt="School Trip Seat Booking: 45 seats, booking closes 3 days before, full bus goes to a waiting list, no consent means the booking is held 48 hours" width="100%">
</p>

# School Trip Seat Booking

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![Project](https://img.shields.io/badge/RP05-Final%20Project-12343B)

## About

School Trip Seat Booking helps students book a seat on the 45-seat school trip bus, and helps parents and the school see who has a confirmed seat.

## How to use it

1. Open the trip page and press **Book** at least 3 days before the trip.

2. If you get a seat, ask your parent to give consent within 48 hours, or the booking is cancelled. If the bus is full, you join the waiting list.

3. Check your booking status: confirmed, held, waiting list or cancelled.

## The booking rules

![Flowcharts of the two rules: can_book gives closed, waiting_list or booked; booking_status gives confirmed, held or cancelled](docs/images/rules.png)

| Rule | Value in `rules.py` | What happens |
|---|---|---|
| Seats on the bus | `BUS_SEATS = 45` | When 45 seats are booked, the next student goes to the **waiting list** |
| Booking closes | `BOOKING_CLOSES_DAYS_BEFORE = 3` | Less than 3 days before the trip, booking is **closed** |
| Special rule: parent consent | `CONSENT_HOLD_HOURS = 48` | Without consent the booking is **held**; after 48 hours it is **cancelled** |

## Project files

| File | What it does |
|---|---|
| `rules.py` | The two rule functions: `can_book` and `booking_status` |
| `test_rules.py` | The test cases TC1 to TC4, run with pytest |
| `.github/pull_request_template.md` | The template every pull request fills in |
| `docs/images/` | The images used in this README |

## Run the tests

We ran the tests with Python 3.13 and pytest 9.

```bash
pip install pytest
python -m pytest -v
```

![pytest output after the fix: 6 passed](docs/images/tests-after-fix.png)

## Test cases

We test the edge of each rule and the value just past it.

| ID | Function | Input | Expected result | Why this value |
|---|---|---|---|---|
| TC1 | `can_book` | 44 seats booked, 10 days before | `"booked"` | Edge: the last free seat |
| TC2 | `can_book` | 45 seats booked, 10 days before | `"waiting_list"` | Just past: the bus is full |
| TC3 | `booking_status` | no consent, 47 hours | `"held"` | Just before the 48-hour limit |
| TC4 | `booking_status` | no consent, 48 hours | `"cancelled"` | Exactly at the 48-hour limit |

## The bug we found and fixed

TC3 found the bug. `booking_status(False, 47)` gave `"cancelled"`, but the special rule says the booking is still `"held"` before 48 hours.

The wrong line was `rules.py` line 5: `CONSENT_HOLD_HOURS = 24`. We changed only this line to `CONSENT_HOLD_HOURS = 48`, and now all tests pass. The bug issue was closed by the fix pull request.

![pytest output before the fix: TC3 failed, assert 'cancelled' == 'held'](docs/images/tests-before-fix.png)

## How to add a change

1. Open an issue for the change, then create your own branch from the issue and use your name (for example `tests-saleh`).

2. Commit your change with a clear message, then open a pull request and fill in the template.

3. Ask a teammate to review it. The teammate approves and merges it into `main`. Never merge your own pull request.

![The team workflow: issue, branch, commit, pull request, review, merge](docs/images/workflow.png)

## Team

**Moataz Al-Harthi** – Product Owner

**Khaled Al-Otaibi** – Software Developer

**Basel Al-Muqbil** – QA Tester

**Saleh Al-Samaani** – QA Engineer

## How we checked our work

The project was reviewed with Claude Code to make sure we were on the right track.
