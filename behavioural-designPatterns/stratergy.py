'''
Docstring for behavioural-designPatterns.stratergy
The Strategy Pattern is a behavioral design pattern that enables selecting an algorithm's behavior at runtime.
Instead of implementing a single algorithm directly, code receives run-time instructions as to which in a family of algorithms to use.

This means you can define a set of algorithms, encapsulate each one, and make them interchangeable.
The Strategy Pattern lets the algorithm vary independently from clients that use it.
'''
# Bad/Non-Pattern Implementation

# Class implementing Ride Matching Service
class RideMatchingService:
    def match_rider(self, rider_location, matching_type):
        # Match rider using different hardcoded strategies
        if matching_type == "NEAREST":
            # Find nearest driver
            print(f"Matching rider at {rider_location} with nearest driver.")
        elif matching_type == "SURGE_PRIORITY":
            # Match based on surge area logic
            print(f"Matching rider at {rider_location} based on surge pricing priority.")
        elif matching_type == "AIRPORT_QUEUE":
            # Use FIFO-based airport queue logic
            print(f"Matching rider at {rider_location} from airport queue.")
        else:
            print("Invalid matching strategy provided.")

# Client Code
def main():
    service = RideMatchingService()

    # Try different strategies
    service.match_rider("Downtown", "NEAREST")
    service.match_rider("City Center", "SURGE_PRIORITY")
    service.match_rider("Airport Terminal 1", "AIRPORT_QUEUE")

if __name__ == "__main__":
    main()

# Good/Pattern Implementation

from abc import ABC, abstractmethod

# ==============================
# Strategy Interface
# ==============================
class MatchingStrategy(ABC):
    @abstractmethod
    def match(self, rider_location):
        pass

# ==============================
# Concrete Strategy: Nearest Driver
# ==============================
class NearestDriverStrategy(MatchingStrategy):
    def match(self, rider_location):
        print(f"Matching with the nearest available driver to {rider_location}")
        # Distance-based matching logic

# ==============================
# Concrete Strategy: Airport Queue
# ==============================
class AirportQueueStrategy(MatchingStrategy):
    def match(self, rider_location):
        print(f"Matching using FIFO airport queue for {rider_location}")
        # Match first-in-line driver for airport pickup

# ==============================
# Concrete Strategy: Surge Priority
# ==============================
class SurgePriorityStrategy(MatchingStrategy):
    def match(self, rider_location):
        print(f"Matching rider using surge pricing priority near {rider_location}")
        # Prioritize high-surge zones or premium drivers

# ==============================
# Context Class: RideMatchingService
# ==============================
class RideMatchingService:
    def __init__(self, strategy):
        self.strategy = strategy  # Constructor injection of strategy

    def set_strategy(self, strategy):
        self.strategy = strategy  # Setter injection to change strategy dynamically

    def match_rider(self, location):
        self.strategy.match(location)  # Delegates the matching logic to the strategy

# ==============================
# Client Code
# ==============================
def main():
    # Using airport queue strategy
    ride_matching_service = RideMatchingService(AirportQueueStrategy())
    ride_matching_service.match_rider("Terminal 1")

    # Using nearest driver strategy and later switching to surge priority
    ride_matching_service2 = RideMatchingService(NearestDriverStrategy())
    ride_matching_service2.match_rider("Downtown")
    ride_matching_service2.set_strategy(SurgePriorityStrategy())
    ride_matching_service2.match_rider("Downtown")

if __name__ == "__main__":
    main()
