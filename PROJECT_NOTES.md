# Project notes

## Problem statement
Manual appointment registers can lead to overlapping bookings, unclear cancellations and difficulty retrieving schedules. This project models one reception desk using a menu-driven Python program.

## Booking algorithm
1. Receive patient ID, doctor ID, date and time.
2. Confirm that the patient and doctor IDs exist.
3. Validate the date and check that the doctor offers the requested time.
4. Scan active appointments for the same date and time.
5. Reject the request if the doctor or patient already has an active appointment.
6. Otherwise create an appointment ID, save the record and show confirmation.

## Main modules
| Module | Function | Purpose |
|---|---|---|
| Patient records | `patient()` | Register or update a patient |
| Doctor records | `doctor()` | Maintain doctor working slots |
| Availability | `check()` | Validate IDs, date, slot and conflicts |
| Booking | `book()` | Create or move an appointment |
| Cancellation | `cancel()` | Mark an appointment cancelled |
| Search | `search()` | Find matching records |
| Reports | `report()` | Count booked and cancelled appointments |
| Storage | `save()`, `restore()` | Persist and rebuild records using JSON |

## Data model
- `Person`: shared `name` field
- `Patient`: inherits from `Person`
- `Doctor`: inherits from `Person` and stores daily slots
- `Appointment`: patient ID, doctor ID, date, time and status
- `Hospital`: owns patient, doctor and appointment dictionaries

## Python concepts
Variables and data types, conditionals, loops, dictionaries, tuples, sets, functions, classes, inheritance, dataclasses, exceptions, date handling, JSON serialization and file handling.

## Test cases to demonstrate
1. Book an available slot — accepted.
2. Book the same doctor at the same time — rejected.
3. Book the same patient with another doctor at the same time — rejected.
4. Use an unknown patient or doctor ID — rejected.
5. Request a time outside the doctor's schedule — rejected.
6. Cancel an appointment — status becomes `Cancelled` and the slot can be reused.
7. Restart and search — saved records are restored from JSON.

## Notes
The demo uses a date one day after the date on which it is run, so it remains valid when demonstrated later. All demonstration names and records are fictional.
