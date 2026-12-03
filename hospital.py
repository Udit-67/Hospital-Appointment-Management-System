"""Hospital Appointment Management System.
Run: python hospital.py
Requires Python 3.10 or newer. Uses only the Python standard library.
"""
import json
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

SLOTS = ("09:00", "09:30", "10:00", "10:30")
DEFAULT = Path(__file__).with_name("hospital.json")


@dataclass
class Person:
    name: str


@dataclass
class Patient(Person):
    pass


@dataclass
class Doctor(Person):
    slots: list


@dataclass
class Appointment:
    patient: str
    doctor: str
    day: str
    time: str
    status: str = "Booked"


class Hospital:
    def __init__(self, path=DEFAULT):
        self.path = Path(path)
        data = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else {}
        self.patients = self.restore(data.get("patients", {}), Patient)
        self.doctors = self.restore(data.get("doctors", {}), Doctor)
        self.visits = self.restore(data.get("visits", {}), Appointment)

    @staticmethod
    def restore(rows, kind):
        return {key: kind(**value) for key, value in rows.items()}

    def save(self):
        data = {}
        for key in ("patients", "doctors", "visits"):
            data[key] = {i: asdict(row) for i, row in getattr(self, key).items()}
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps(data, indent=2), encoding="utf-8")
        temp.replace(self.path)

    def patient(self, pid, name, update=False):
        if not pid or not name.strip():
            raise ValueError("Enter an ID and a name.")
        if update and pid not in self.patients:
            raise ValueError("Unknown patient.")
        if not update and pid in self.patients:
            raise ValueError("Patient ID already exists.")
        self.patients[pid] = Patient(name.strip())
        self.save()
        return "Patient saved."

    def doctor(self, did, name, slots):
        if not did or not name.strip() or not slots or set(slots) - set(SLOTS):
            raise ValueError("Enter an ID, name and valid daily slots.")
        for visit in self.visits.values():
            if visit.doctor == did and visit.status == "Booked" and visit.time not in slots:
                raise ValueError("Move or cancel affected bookings first.")
        self.doctors[did] = Doctor(name.strip(), sorted(set(slots)))
        self.save()
        return "Doctor schedule saved."

    def check(self, pid, did, day, time, exclude=None):
        if pid not in self.patients or did not in self.doctors:
            raise ValueError("Unknown patient or doctor.")
        requested_day = date.fromisoformat(day)
        if requested_day.isoformat() != day or requested_day < date.today():
            raise ValueError("Use today or a future date in YYYY-MM-DD format.")
        if time not in self.doctors[did].slots:
            raise ValueError("Outside doctor schedule.")
        for aid, visit in self.visits.items():
            if aid != exclude and visit.status == "Booked" and (visit.day, visit.time) == (day, time):
                if visit.doctor == did:
                    raise ValueError("Doctor already booked.")
                if visit.patient == pid:
                    raise ValueError("Patient already booked.")

    def active(self, aid):
        if aid not in self.visits or self.visits[aid].status != "Booked":
            raise ValueError("Select an active appointment ID.")
        return self.visits[aid]

    def book(self, pid, did, day, time, aid=None):
        if aid is not None:
            self.active(aid)
        self.check(pid, did, day, time, aid)
        if aid is None:
            aid = f"A{len(self.visits) + 1}"
        self.visits[aid] = Appointment(pid, did, day, time)
        self.save()
        return f"{aid} booked for {day} at {time}."

    def cancel(self, aid):
        self.active(aid).status = "Cancelled"
        self.save()
        return f"{aid} cancelled."

    def search(self, term):
        rows = []
        for group in (self.patients, self.doctors, self.visits):
            for key, row in group.items():
                line = f"{key} " + " ".join(str(v) for v in asdict(row).values())
                if term.casefold() in line.casefold():
                    rows.append(line)
        return "\n".join(rows) or "No matches."

    def report(self):
        rows = ["Doctor   Booked Cancelled"]
        for did in self.doctors:
            counts = {"Booked": 0, "Cancelled": 0}
            for visit in self.visits.values():
                if visit.doctor == did:
                    counts[visit.status] += 1
            rows.append(f"{did:<8} {counts['Booked']:>6}   {counts['Cancelled']:>9}")
        return "\n".join(rows)


def menu(h):
    def ask(label):
        return input(label + " > ").strip()

    print("Hospital desk | daily slot options:", ", ".join(SLOTS))
    while True:
        print("\n1 Add patient | 2 Edit patient | 3 Set doctor | 4 Check slot | 5 Book")
        print("6 Move booking | 7 Cancel | 8 Search/list | 9 Report | 0 Exit")
        try:
            action = ask("Choice")
            if action == "0":
                return
            if action in ("1", "2"):
                result = h.patient(ask("Patient ID"), ask("Name"), action == "2")
            elif action == "3":
                did, name = ask("Doctor ID"), ask("Name")
                result = h.doctor(did, name, ask("Daily slots separated by spaces").split())
            elif action in ("4", "5", "6"):
                aid = ask("Appointment ID") if action == "6" else None
                if aid:
                    h.active(aid)
                if action == "6" and not aid:
                    raise ValueError("Enter appointment ID.")
                pid, did = ask("Patient ID"), ask("Doctor ID")
                day, time = ask("Date YYYY-MM-DD"), ask("Time HH:MM")
                if action == "4":
                    h.check(pid, did, day, time)
                    result = "Slot available."
                else:
                    result = h.book(pid, did, day, time, aid)
            elif action == "7":
                result = h.cancel(ask("Appointment ID"))
            elif action == "8":
                result = h.search(ask("ID, name or date (blank lists all)"))
            elif action == "9":
                result = h.report()
            else:
                raise ValueError("Choose a number from 0 to 9.")
            print(result)
        except (ValueError, OSError) as error:
            print("Rejected:", error)


if __name__ == "__main__":
    try:
        menu(Hospital())
    except (OSError, TypeError, ValueError, EOFError) as error:
        print("Session ended:", error)
