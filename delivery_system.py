import json
import math
import csv


# Function to calculate Euclidean distance
def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )


def run_delivery_system():

    # Read JSON file
    with open("data.json", "r") as file:
        data = json.load(file)

    # Handle warehouses in both formats
    if isinstance(data["warehouses"], list):
        warehouses = {
            w["id"]: w["location"]
            for w in data["warehouses"]
        }
    else:
        warehouses = data["warehouses"]

    # Handle agents in both formats
    if isinstance(data["agents"], list):
        agents = {
            a["id"]: a["location"]
            for a in data["agents"]
        }
    else:
        agents = data["agents"]

    packages = data["packages"]

    # Report dictionary
    report = {}

    for agent_id in agents:
        report[agent_id] = {
            "packages_delivered": 0,
            "total_distance": 0
        }

    # Bonus: new agent joins mid-day
    mid_point = len(packages) // 2

    agents["A4"] = [25, 25]

    report["A4"] = {
        "packages_delivered": 0,
        "total_distance": 0
    }

    # Process packages
    for index, package in enumerate(packages):

        # Support both "warehouse" and "warehouse_id"
        warehouse_id = package.get(
            "warehouse_id",
            package.get("warehouse")
        )

        warehouse_location = warehouses[warehouse_id]

        destination = package["destination"]

        nearest_agent = None
        min_distance = float("inf")

        # Before A4 joins
        if index < mid_point:
            available_agents = {
                k: v
                for k, v in agents.items()
                if k != "A4"
            }

        # After A4 joins
        else:
            available_agents = agents

        # Find nearest agent
        for agent_id, location in available_agents.items():

            d = distance(
                location,
                warehouse_location
            )

            if d < min_distance:
                min_distance = d
                nearest_agent = agent_id

        # Calculate distance
        pickup_distance = distance(
            agents[nearest_agent],
            warehouse_location
        )

        delivery_distance = distance(
            warehouse_location,
            destination
        )

        total_distance = (
            pickup_distance +
            delivery_distance
        )

        report[nearest_agent]["packages_delivered"] += 1
        report[nearest_agent]["total_distance"] += total_distance

    # Verify package count
    total_delivered = sum(
        report[a]["packages_delivered"]
        for a in report
    )

    assert total_delivered == len(packages)

    # Calculate efficiency
    for agent_id in report:

        delivered = report[agent_id]["packages_delivered"]

        if delivered > 0:
            efficiency = (
                report[agent_id]["total_distance"] / delivered
            )
        else:
            efficiency = 0

        report[agent_id]["total_distance"] = round(
            report[agent_id]["total_distance"],
            2
        )

        report[agent_id]["efficiency"] = round(
            efficiency,
            2
        )

    # Best agent = lowest efficiency
    best_agent = min(
        report,
        key=lambda x:
        report[x]["efficiency"]
        if report[x]["packages_delivered"] > 0
        else float("inf")
    )

    report["best_agent"] = best_agent

    # Save report.json
    with open("report.json", "w") as file:
        json.dump(report, file, indent=4)

    # Bonus: export top performer to CSV
    with open(
        "top_performer.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Agent",
            "Packages Delivered",
            "Total Distance",
            "Efficiency"
        ])

        writer.writerow([
            best_agent,
            report[best_agent]["packages_delivered"],
            report[best_agent]["total_distance"],
            report[best_agent]["efficiency"]
        ])

    # Print report
    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    run_delivery_system()