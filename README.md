# Smart Delivery Route Optimization System

## Project Overview

The Smart Delivery Route Optimization System is a Python-based
application designed to optimize delivery routes and schedules.

The system represents delivery locations as a weighted graph,
uses Dijkstra's algorithm to find shortest routes, and applies
priority-based greedy scheduling for deliveries.

## Objectives

- Represent delivery locations using a graph.
- Find efficient delivery routes.
- Calculate shortest paths using Dijkstra's algorithm.
- Schedule deliveries according to priority.
- Visualize optimized routes.
- Measure algorithm execution time.
- Handle invalid inputs and disconnected locations.

## Data Structures Used

1. Graph
2. Adjacency List
3. Priority Queue / Min Heap
4. Dictionary / Hash Table
5. Lists

## Algorithms Used

### Dijkstra's Shortest Path

Dijkstra's algorithm is used to calculate the shortest route
between two delivery locations.

### Greedy Scheduling

Deliveries are scheduled according to their priority using
a priority queue.

## Main Features

- Delivery network display
- Add delivery locations
- Add roads and distances
- Shortest route calculation
- Delivery scheduling
- Route visualization
- Performance analysis
- Error handling
- Disconnected route detection

## Project Structure

```text
Smart-Delivery-Route-Optimization/
│
├── main.py
├── graph.py
├── scheduler.py
├── visualization.py
├── benchmark.py
├── requirements.txt
├── README.md
└── screenshots/