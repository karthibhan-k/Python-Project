import os
import django
from bson import ObjectId

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from rides.mongodb import rides_col, bookings_col

# 1. Create a dummy ride
ride_id = rides_col.insert_one({
    "source": "CityA",
    "destination": "CityB",
    "date": "2026-05-01",
    "time": "10:00",
    "seats": 4,
    "driver": "driver1"
}).inserted_id

print(f"Created ride: {ride_id}")

# 2. Try to book it
passenger = "pass1"
ride_id_str = str(ride_id)

try:
    ride = rides_col.find_one({"_id": ObjectId(ride_id_str)})
    if not ride:
        print("Ride not found")
    else:
        print(f"Found ride: {ride['source']}")
        
        # This mirrors the logic in views.py
        rides_col.update_one({"_id": ObjectId(ride_id_str)}, {"$inc": {"seats": -1}})
        
        booking = {
            "ride_id": ride_id_str,
            "passenger": passenger,
            "source": ride["source"],
            "destination": ride["destination"],
            "date": ride["date"],
            "time": ride["time"],
            "driver": ride["driver"]
        }
        bookings_col.insert_one(booking)
        print("Booking success")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
