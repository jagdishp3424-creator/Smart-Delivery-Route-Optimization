import matplotlib.pyplot as plt


def visualize_route(path, distance):
    if not path:
        print("No route available for visualization.")
        return

    x = list(range(len(path)))
    y = [0] * len(path)

    plt.figure(figsize=(10, 4))

    plt.plot(
        x,
        y,
        marker="o",
        linewidth=2
    )

    for i, location in enumerate(path):
        plt.text(
            i,
            0.05,
            location,
            ha="center"
        )

    plt.title(
        f"Optimized Delivery Route | Distance: {distance} km"
    )

    plt.xlabel("Route Sequence")
    plt.ylabel("Delivery Path")

    plt.grid(True)
    plt.tight_layout()
    plt.show()