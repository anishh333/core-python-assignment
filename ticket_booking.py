def get_available_seats(total_seats, booked):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked]

def book_seat(booked, seat):
    if seat in booked:
        print(f"Seat {seat} is already booked.")
    else:
        booked.append(seat)
    return booked

def cancel_seat(booked, seat):
    if seat in booked:
        booked.remove(seat)
    else:
        print(f"Seat {seat} is not booked yet.")
    return booked


if __name__ == "__main__":
    total_seats = int(input("Enter total number of seats: "))
    booked_seats = list(map(int, input("Enter already booked seats (space separated): ").split()))

    book = int(input("Enter seat number to book: "))
    booked_seats = book_seat(booked_seats, book)

    cancel = int(input("Enter seat number to cancel: "))
    booked_seats = cancel_seat(booked_seats, cancel)

    available = get_available_seats(total_seats, booked_seats)
    print(f"Available seats: {available}")
