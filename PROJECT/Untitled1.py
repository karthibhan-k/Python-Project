# GreenRide - Green Transportation Carpool System 

rides = []

def add_ride():
    print("\n--- Add Ride ---")
    source = input("Enter source: ")
    destination = input("Enter destination: ")
    time = input("Enter time: ")
    seats = int(input("Enter seats: "))

    ride = {
        "source": source,
        "destination": destination,
        "time": time,
        "seats": seats
    }

    rides.append(ride)
    print("Ride added successfully!\n")


def search_ride():
    print("\n--- Search Ride ---")
    source = input("Enter source: ")
    destination = input("Enter destination: ")

    found = False

    for ride in rides:
        if ride["source"] == source and ride["destination"] == destination:
            if ride["seats"] > 0:
                print("\nRide Found:")
                print("Source:", ride["source"])
                print("Destination:", ride["destination"])
                print("Time:", ride["time"])
                print("Seats:", ride["seats"])

                choice = input("Book ride? (yes/no): ")
                if choice.lower() == "yes":
                    ride["seats"] -= 1
                    print("Ride booked successfully!\n")

                found = True

    if not found:
        print("No rides available.\n")


while True:
    print("===== GreenRide Carpool =====")
    print("1. Add Ride")
    print("2. Search Ride")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_ride()
    elif choice == "2":
        search_ride()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice\n")