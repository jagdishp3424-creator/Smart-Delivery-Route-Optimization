from graph import DeliveryGraph
from scheduler import DeliveryScheduler
from visualization import visualize_route
from benchmark import benchmark


def load_sample_data(graph , scheduler):

    locations = [
        "Warehouse",
        "Delhi",
        "Gurgaon",
        "Noida",
        "Faridabad",
        "Ghaziabad"
    ]

    for location in locations:
        graph.add_location(location)

    roads = [
        ("Warehouse", "Delhi", 10),
        ("Warehouse", "Gurgaon", 8),
        ("Delhi", "Noida", 12),
        ("Delhi", "Ghaziabad", 9),
        ("Gurgaon", "Faridabad", 7),
        ("Faridabad", "Noida", 6),
        ("Noida", "Ghaziabad", 5)
    ]

    for source, destination, distance in roads:
        graph.add_road(source, destination, distance)

    scheduler.add_delivery("D001", "Delhi", 3)
    scheduler.add_delivery("D002", "Noida", 5)
    scheduler.add_delivery("D003", "Faridabad", 2)
    scheduler.add_delivery("D004", "Ghaziabad", 4)


def main():

    graph = DeliveryGraph()
    scheduler = DeliveryScheduler()

    load_sample_data(graph, scheduler)

    while True:

        print("\n" + "=" * 55)
        print("       SMART DELIVERY ROUTE OPTIMIZATION")
        print("=" * 55)

        print("1. Display Delivery Network")
        print("2. Add Location")
        print("3. Add Road")
        print("4. Find Shortest Route")
        print("5. Show Delivery Schedule")
        print("6. Visualize Optimized Route")
        print("7. Performance Analysis")
        print("8. Add Delivery")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            graph.display_graph()

        elif choice == "2":

            location = input("Enter location name: ")

            if graph.add_location(location):
                print("Location added successfully.")
            else:
                print("Location already exists.")

        elif choice == "3":

            source = input("Enter source location: ")
            destination = input("Enter destination location: ")

            try:
                distance = float(input("Enter distance (km): "))

                if distance <= 0:
                    print("Distance must be positive.")
                    continue

                graph.add_road(source, destination, distance)

                print("Road added successfully.")

            except ValueError:
                print("Invalid distance.")

        elif choice == "4":

            start = input("Enter starting location: ")
            end = input("Enter destination: ")

            path, distance = graph.shortest_path(start, end)

            if path:
                print("\nShortest Route:")
                print(" -> ".join(path))
                print(f"Total Distance: {distance} km")
            else:
                print("No route available.")

        elif choice == "5":

            scheduler.show_schedule()

        elif choice == "6":

            start = input("Enter starting location: ")
            end = input("Enter destination: ")

            path, distance = graph.shortest_path(start, end)

            if path:
                print("Optimized Route:")
                print(" -> ".join(path))
                visualize_route(path, distance)
            else:
                print("No route available.")

        elif choice == "7":

            start = input("Enter starting location: ")
            end = input("Enter destination: ")

            benchmark(graph, start, end)

        elif choice == "8":

            delivery_id = input("Enter delivery ID: ")
            location = input("Enter delivery location: ")

            try:
                priority = int(input("Enter priority (1-5): "))

                if priority < 1 or priority > 5:
                    print("Priority must be between 1 and 5.")
                    continue

                scheduler.add_delivery(
                    delivery_id,
                    location,
                    priority
                )

                print("Delivery added successfully.")

            except ValueError:
                print("Invalid priority.")

        elif choice == "0":

            print("\nThank you for using Smart Delivery Route Optimization System.")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()