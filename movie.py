import uuid
import random
import time

movies = {
    "m1": {"title": "Interstellar", "price": 200},
    "m2": {"title": "Inception", "price": 180},
    "m3": {"title": "Avengers: Endgame", "price": 220},
    "m4": {"title": "Joker", "price": 160},
    "m5": {"title": "Oppenheimer", "price": 250}
}

shows = {
    "s1": {"movie_id": "m1", "time": "6:00 PM"},
    "s2": {"movie_id": "m1", "time": "9:00 PM"},
    "s3": {"movie_id": "m2", "time": "5:00 PM"},
    "s4": {"movie_id": "m3", "time": "7:30 PM"},
    "s5": {"movie_id": "m4", "time": "4:00 PM"},
    "s6": {"movie_id": "m5", "time": "8:00 PM"}
}

seats_db = {}

# ------------------------------
# INITIALIZATION
# ------------------------------

def initialize_seats():
    for show_id in shows:
        seats_db[show_id] = {}
        for r in range(5):
            for c in range(5):
                seats_db[show_id][(r, c)] = "A"

# ------------------------------
# INPUT VALIDATION
# ------------------------------

def get_valid_number(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("⚠️ Enter a valid number!")

def get_valid_movie():
    while True:
        movie_id = input("\nEnter Movie ID: ")
        if movie_id in movies:
            return movie_id
        print("⚠️ Invalid Movie ID!")

def get_valid_show(movie_id):
    while True:
        show_id = input("\nEnter Show ID: ")
        if show_id in shows and shows[show_id]["movie_id"] == movie_id:
            return show_id
        print("⚠️ Invalid Show ID!")

# ------------------------------
# DISPLAY
# ------------------------------

def display_movies():
    print("\n🎬 AVAILABLE MOVIES")
    print("----------------------")
    for m_id, m in movies.items():
        print(f"{m_id} → {m['title']} (₹{m['price']})")

def display_shows(movie_id):
    print("\n⏰ AVAILABLE SHOWS")
    print("----------------------")
    for s_id, s in shows.items():
        if s["movie_id"] == movie_id:
            print(f"{s_id} → {s['time']}")

def display_seats(show_id):
    print("\n💺 SEAT LAYOUT (5x5)")
    print("A = Available | B = Booked\n")
    for r in range(5):
        row = ""
        for c in range(5):
            row += seats_db[show_id][(r, c)] + " "
        print(row)

# ------------------------------
# BOOKING
# ------------------------------

def check_seats(show_id, selected_seats):
    for seat in selected_seats.values():
        if seat not in seats_db[show_id]:
            print(f"❌ Invalid seat: {seat}")
            return False
        if seats_db[show_id][seat] == "B":
            print(f"❌ Seat already booked: {seat}")
            return False
    return True

def confirm_booking(show_id, selected_seats):
    for seat in selected_seats.values():
        seats_db[show_id][seat] = "B"

# ------------------------------
# PRICING
# ------------------------------

def calculate_price(movie_id, count):
    return movies[movie_id]["price"] * count

# ------------------------------
# PAYMENT (UPDATED)
# ------------------------------

def process_payment(amount):
    print(f"\n💳 Processing payment of ₹{amount}...")
    attempts = 3

    while attempts > 0:
        print("\nSelect Payment Method:")
        print("1. UPI")
        print("2. Card")
        print("3. Net Banking")

        choice = input("Enter choice (1-3): ")

        if choice not in ["1", "2", "3"]:
            print("⚠️ Invalid choice!")
            continue

        print("⏳ Processing...")
        time.sleep(1.5)

        success = random.randint(1, 10) <= 9  # 90% success

        if success:
            print("✅ Payment Successful!")
            return True
        else:
            attempts -= 1
            print(f"❌ Payment Failed! Attempts left: {attempts}")

    print("🚫 Payment failed. Booking cancelled.")
    return False

# ------------------------------
# TICKET
# ------------------------------

def generate_ticket(booking_id, movie, show, seats, total):
    print("\n🎟️ BOOKING CONFIRMED")
    print("----------------------------")
    print(f"Booking ID : {booking_id}")
    print(f"Movie      : {movie}")
    print(f"Show Time  : {show}")
    print(f"Seats      : {list(seats.values())}")
    print(f"Total Paid : ₹{total}")
    print("----------------------------")

    print("\n📱 QR CODE (SIMULATED)")
    print("########################")
    print(f"#   {booking_id}   #")
    print("########################")

# ------------------------------
# MAIN
# ------------------------------

def run_app():
    initialize_seats()

    display_movies()
    movie_id = get_valid_movie()

    display_shows(movie_id)
    show_id = get_valid_show(movie_id)

    display_seats(show_id)

    print("\n🎯 Seat Booking")
    n = get_valid_number("Enter number of seats: ")

    selected_seats = {}
    for i in range(1, n + 1):
        print(f"\nSeat {i}:")
        r = get_valid_number("Row (0-4): ")
        c = get_valid_number("Col (0-4): ")
        selected_seats[i] = (r, c)

    # Step 1: Check seats
    if not check_seats(show_id, selected_seats):
        return

    # Step 2: Price
    total = calculate_price(movie_id, n)
    print(f"\n💰 Total Amount: ₹{total}")

    # Step 3: Payment FIRST
    if not process_payment(total):
        return

    # Step 4: Confirm booking AFTER payment
    confirm_booking(show_id, selected_seats)

    booking_id = str(uuid.uuid4())[:8]

    generate_ticket(
        booking_id,
        movies[movie_id]["title"],
        shows[show_id]["time"],
        selected_seats,
        total
    )

# RUN
run_app()
