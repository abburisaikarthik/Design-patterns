'''
Docstring for structural-designPatterns.facade

The Facade Pattern is a structural design pattern that provides a simplified interface to a complex system of objects.

It allows you to access the functionality of a complex system without having to understand the internal workings of the system.
'''

# Bad / violation of Facade Pattern
# Service class responsible for handling payments
class PaymentService:
    def make_payment(self, account_id, amount):
        print(f"Payment of ₹{amount} successful for account {account_id}")

# Service class responsible for reserving seats
class SeatReservationService:
    def reserve_seat(self, movie_id, seat_number):
        print(f"Seat {seat_number} reserved for movie {movie_id}")

# Service class responsible for sending notifications
class NotificationService:
    def send_booking_confirmation(self, user_email):
        print(f"Booking confirmation sent to {user_email}")

# Service class for managing loyalty/reward points
class LoyaltyPointsService:
    def add_points(self, account_id, points):
        print(f"{points} loyalty points added to account {account_id}")

# Service class for generating movie tickets
class TicketService:
    def generate_ticket(self, movie_id, seat_number):
        print(f"Ticket generated for movie {movie_id}, Seat: {seat_number}")


# Client Code
if __name__ == "__main__":
    # Booking a movie ticket manually (without a facade)

    # Step 1: Make payment
    payment_service = PaymentService()
    payment_service.make_payment("user123", 500)

    # Step 2: Reserve seat
    seat_reservation_service = SeatReservationService()
    seat_reservation_service.reserve_seat("movie456", "A10")

    # Step 3: Send booking confirmation via email
    notification_service = NotificationService()
    notification_service.send_booking_confirmation("user@example.com")

    # Step 4: Add loyalty points to user's account
    loyalty_points_service = LoyaltyPointsService()
    loyalty_points_service.add_points("user123", 50)

    # Step 5: Generate the ticket
    ticket_service = TicketService()
    ticket_service.generate_ticket("movie456", "A10")
# This code is complex and requires knowledge of multiple services.


# Good implementation of Facade Pattern
from abc import ABC, abstractmethod
# Service class responsible for handling payments
class PaymentService:
    def make_payment(self, account_id, amount):
        print(f"Payment of ₹{amount} successful for account {account_id}")

# Service class responsible for reserving seats
class SeatReservationService:
    def reserve_seat(self, movie_id, seat_number):
        print(f"Seat {seat_number} reserved for movie {movie_id}")

# Service class responsible for sending notifications
class NotificationService:
    def send_booking_confirmation(self, user_email):
        print(f"Booking confirmation sent to {user_email}")

# Service class for managing loyalty/reward points
class LoyaltyPointsService:
    def add_points(self, account_id, points):
        print(f"{points} loyalty points added to account {account_id}")

# Service class for generating movie tickets
class TicketService:
    def generate_ticket(self, movie_id, seat_number):
        print(f"Ticket generated for movie {movie_id}, Seat: {seat_number}")


# ========== The MovieBookingFacade class  ==============
class MovieBookingFacade:
    # Constructor to initialize all the subsystem services.
    def __init__(self):
        self.payment_service = PaymentService()
        self.seat_reservation_service = SeatReservationService()
        self.notification_service = NotificationService()
        self.loyalty_points_service = LoyaltyPointsService()
        self.ticket_service = TicketService()

    # Method providing a simplified interface for booking a movie ticket
    def book_movie_ticket(self, account_id, movie_id, seat_number, user_email, amount):
        self.payment_service.make_payment(account_id, amount)
        self.seat_reservation_service.reserve_seat(movie_id, seat_number)
        self.ticket_service.generate_ticket(movie_id, seat_number)
        self.loyalty_points_service.add_points(account_id, 50)
        self.notification_service.send_booking_confirmation(user_email)

        # Indicate successful completion of the entire booking process.
        print("Movie ticket booking completed successfully!")


# Client Code
if __name__ == "__main__":
    # Booking a movie ticket manually (using facade)
    movie_booking_facade = MovieBookingFacade()
    movie_booking_facade.book_movie_ticket("user123", "movie456", "A10", "user@example.com", 500)
