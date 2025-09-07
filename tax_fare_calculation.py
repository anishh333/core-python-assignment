BASE_FARE = 50
DISTANCE_RATE = 10

def calculate_fare(distance):
    return BASE_FARE + (distance * DISTANCE_RATE)

if __name__ == "__main__":
    trips = list(map(int, input("Enter distances of trips (space separated): ").split()))
    total = 0

    for i, dist in enumerate(trips, start=1):
        fare = calculate_fare(dist)
        total += fare
        print(f"Trip {i}: ${fare}")

    print(f"Total Fare: ${total}")
