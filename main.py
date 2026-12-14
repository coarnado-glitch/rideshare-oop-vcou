


class Ride:
    def __init__(self, distance_km):
        self.distance_km = distance_km
        self.base_rate = 15.00

    def calculate_fare(self):
        return self.base_rate + (self.distance_km * 3.00)

    def start_ride(self):
        print("Starting Regular Ride.")

    def complete_ride(self):
        print("Ride Completed.")


class PremiumRide(Ride):
    def __init__(self, distance_km, snack):
        super().__init__(distance_km)
        self.__complimentary_snack = snack
        self.__base_rate = 15.00

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)

    def start_ride(self):
        print("Starting VIP Premium Ride. Enjoy your snacks!")

    def complete_ride(self):
        print("VIP RECEIPT")
        print("Fare: Php {:.2f}".format(self.calculate_fare()))
        print("Complimentary Snack: {}".format(self.__complimentary_snack))


class RideDispatcher:
    def process_ride_queue(self, ride_list):
        print("=== Dispatching Ride Queue ===")

        total_revenue = 0.0

        for ride in ride_list:
            ride.start_ride()
            ride.complete_ride()
            total_revenue += ride.calculate_fare()
            print()

        print("Total Revenue for this batch: Php {:.2f}".format(total_revenue))


ride1 = Ride(5)
ride2 = PremiumRide(10, "Burger")
ride3 = Ride(8)
ride4 = PremiumRide(12, "Fries")

ride_list = [ride1, ride2, ride3, ride4]

dispatcher = RideDispatcher()
dispatcher.process_ride_queue(ride_list)
