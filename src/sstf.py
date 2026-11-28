def run_sstf(appointments: list[dict]) -> dict:
    remaining = list(appointments)
    current_time = 0
    service_sequence = []
    steps = []
    total_waiting_time = 0

    while remaining:
        shortest = min(
            remaining,
            key=lambda appointment: appointment["service_time"]
        )

        remaining.remove(shortest)

        waiting_time = current_time
        service_time = shortest["service_time"]

        steps.append({
            "queue_number": shortest["queue_number"],
            "name": shortest["name"],
            "waiting_time": waiting_time,
            "service_time": service_time
        })

        total_waiting_time += waiting_time
        current_time += service_time

        service_sequence.append(shortest)

    return {
        "algorithm": "SSTF",
        "service_sequence": service_sequence,
        "steps": steps,
        "total_waiting_time": total_waiting_time,
        "average_waiting_time": (
            total_waiting_time / len(appointments)
            if appointments else 0
        )
    }


def display_sstf_results(results: dict) -> None:
    print("\n--- SSTF (Shortest Service Time First) ---")

    print("\nService Sequence:")
    for appointment in results["service_sequence"]:
        print(
            f"Queue #{appointment['queue_number']} - "
            f"{appointment['name']} - "
            f"{appointment['purpose']} "
            f"({appointment['service_time']} minutes)"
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
