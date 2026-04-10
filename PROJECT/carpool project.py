from pymongo import MongoClient

# Database Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["carpool_db"]
collection = db["rides"]


# Add Ride Function
def add_ride():
    source = input("Enter source: ")
    destination = input("Enter destination: ")
    time = input("Enter time: ")
    seats = int(input("Enter available seats: "))

    ride = {
        "source": source,
        "destination": destination,
        "time": time,
        "seats": seats
    }

    collection.insert_one(ride)
    print("Ride added successfully!")


# Search Ride + Booking
def search_ride():
    source = input("Enter source: ")
    destination = input("Enter destination: ")

    rides = collection.find({
        "source": source,
        "destination": destination,
        "seats": {"$gt": 0}
    })

    for ride in rides:
        print("Source:", ride["source"])
        print("Destination:", ride["destination"])
        print("Seats:", ride["seats"])

        choice = input("Book ride? (yes/no): ")
        if choice.lower() == "yes":
            collection.update_one(
                {"_id": ride["_id"]},
                {"$inc": {"seats": -1}}
            )
            print("Ride booked!")