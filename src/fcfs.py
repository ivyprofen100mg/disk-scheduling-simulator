def run_fcfs(appointments: list[dict]) -> dict:
    current_time = 0
    service_sequence = []
    steps = []
    total_waiting_time = 0

    for appointment in appointments:
        waiting_time = current_time
        service_time = appointment["service_time"]

        steps.append({
            "queue_number": appointment["queue_number"],
            "name": appointment["name"],
            "waiting_time": waiting_time,
            "service_time": service_time
        })

        total_waiting_time += waiting_time
        current_time += service_time

        service_sequence.append(appointment)

    return {
        "algorithm": "FCFS",
        "service_sequence": service_sequence,
        "steps": steps,
        "total_waiting_time": total_waiting_time,
        "average_waiting_time": (
            total_waiting_time / len(appointments)
            if appointments else 0
        )
    }


def display_fcfs_results(results: dict) -> None:
    print("\n--- FCFS (First Come, First Served) ---")

    print("\nService Sequence:")
    for appointment in results["service_sequence"]:
        print(
            f"Queue #{appointment['queue_number']} - "
            f"{appointment['name']} - {appointment['purpose']}"
        )

    print("\nWaiting Time per Resident:")
    for step in results["steps"]:
        print(
            f"Queue #{step['queue_number']} - {step['name']} : "
            f"{step['waiting_time']} minutes"
        )

    print(f"\nTotal Waiting Time: "
          f"{results['total_waiting_time']} minutes")

    print(f"Average Waiting Time: "
          f"{results['average_waiting_time']:.2f} minutes")
