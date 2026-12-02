lass RideDispatcher:
    def process_ride_queue(self, ride_list):
        print(" Dispatching The Ride Queue ")
        total_revenue = 0.0

        for ride in ride_list:
            ride.start_ride()
            total_revenue += ride.calculate_fare()

        print(f"\nTotal Revenue for this batch: ₱{total_revenue:.2f}")
