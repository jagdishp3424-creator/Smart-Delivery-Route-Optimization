import heapq


class DeliveryScheduler:

    def __init__(self):
        self.deliveries = []

    def add_delivery(self, delivery_id, location, priority):
        heapq.heappush(
            self.deliveries,
            (-priority, delivery_id, location)
        )

    def show_schedule(self):
        if not self.deliveries:
            print("\nNo deliveries scheduled.")
            return

        schedule = sorted(self.deliveries)

        print("\n--- OPTIMIZED DELIVERY SCHEDULE ---")

        for number, item in enumerate(schedule, start=1):
            priority, delivery_id, location = item

            print(
                f"{number}. {delivery_id} -> "
                f"{location} | Priority: {-priority}"
            )