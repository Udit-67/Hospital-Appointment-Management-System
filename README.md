# Hospital Appointment Management System Using Python

**Course:** Computational Thinking and Programming (2026CSAE100)  
**University:** Bennett University  
**Academic year:** 2026–27  
**Batch / Section:** 49 / 25

## Project overview
A command-line Python application for a hospital reception desk. It manages patient and doctor records and supports appointment checking, booking, moving, cancellation, searching, reporting and JSON persistence.

## Team
- Udit — project planning, problem analysis, patient management and integration
- Kishlay Jalan — doctor management and availability handling
- Kanav Rajpurohit — appointment booking, scheduling and conflict detection
- Aditya Singh — search functions and appointment reports

## Features
- Register and edit patient records
- Add doctors and their daily working slots
- Check appointment availability
- Book, move and cancel appointments
- Prevent a doctor or patient from having overlapping active appointments
- Search records and produce doctor-wise booked/cancelled counts
- Save and restore data using JSON

## Requirements
- Python 3.10 or newer
- No third-party packages are required

## Run the application
Open a terminal in this folder and run:

```bash
python hospital.py
```

The program displays a menu. Use option `0` to exit.

## Run the demonstration
```bash
python demo.py
```

The demonstration uses `demo_hospital.json`, separate from the regular `hospital.json` file, and schedules its sample appointments for tomorrow.

## Project files
- `hospital.py` — main application and Hospital class
- `demo.py` — reproducible demonstration
- `hospital.json` — starter data file used by the main application
- `demo_hospital.json` — data file used by the demonstration
- `PROJECT_NOTES.md` — design, algorithms, data model and testing notes
- `requirements.txt` — confirms that no external packages are needed

## Scope and limitations
This is a single-desk academic prototype with recurring half-hour slots (`09:00`, `09:30`, `10:00`, `10:30`). It is not a production hospital system and does not include authentication, a database server, payment processing or multiple reception desks. The sample records are fictional.

## Academic documentation
The submitted project report and presentation are included in the `documentation/` folder.
