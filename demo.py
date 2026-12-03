"""Small reproducible demonstration using tomorrow's date.
Run: python demo.py
The demo uses a separate demo_hospital.json file and does not overwrite
your normal hospital.json data.
"""
from datetime import date, timedelta
from pathlib import Path
from hospital import Hospital

DATA = Path(__file__).with_name("demo_hospital.json")
if DATA.exists():
    DATA.unlink()

h = Hospital(DATA)
day = (date.today() + timedelta(days=1)).isoformat()

h.patient("P1", "Aarav Sharma")
h.patient("P2", "Riya Verma")
h.patient("P3", "Kabir Mehta")
h.doctor("D1", "Dr. Mehta", ["09:00", "09:30", "10:00", "10:30"])
h.doctor("D2", "Dr. Rao", ["09:00", "09:30", "10:00", "10:30"])

print("DEMO DATE:", day)
print(h.book("P1", "D1", day, "09:00"))
try:
    h.book("P2", "D1", day, "09:00")
except ValueError as error:
    print("Expected conflict:", error)

print(h.book("P2", "D1", day, "09:30"))
print(h.cancel("A1"))
print(h.book("P3", "D1", day, "09:00"))
print("\nREPORT")
print(h.report())

# Confirm that data can be restored from JSON.
reloaded = Hospital(DATA)
print("\nRELOADED SEARCH")
print(reloaded.search("A2"))
