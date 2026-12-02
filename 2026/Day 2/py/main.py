# Read File
import math

with open("../input.txt") as f:
    data = list(f.readline())

waypoints = ["r", "o", "y", "g", "b", "v"]

def get_distance_from_route(route: list[str]):
    previous_waypoint = "r"
    total_distance = 0

    for instruction in route:
        origin = waypoints.index(previous_waypoint)
        target = waypoints.index(instruction)

        distance = target - origin
        if distance <= 0:
            distance += len(waypoints)

        total_distance += distance
        previous_waypoint = instruction

    return total_distance

answer_a = get_distance_from_route(data)

sorted_program = ""
for waypoint in waypoints:
    sorted_program += waypoint * data.count(waypoint)

sorted_program = "r" * data.count("r") + sorted_program[::-1].replace("r", "")

answer_b = get_distance_from_route(list(sorted_program))

print(f"Part A: {answer_a}\nPart B: {answer_b}")