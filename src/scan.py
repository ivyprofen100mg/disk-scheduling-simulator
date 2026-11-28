def run_scan(
    appointments: list[dict],
    direction: str = "right"
) -> dict:

    normalized_dir = direction.strip().lower()

    if normalized_dir not in ("left", "right"):
        raise ValueError("Direction must be 'left' or 'right'.")

    sorted_appointments = sorted(
        appointments,
        key=lambda appointment: (
            appointment["appointment_minutes"],
            appointment["queue_number"]
        )
    )

    if normalized_dir == "left":
        sorted_appointments.reverse()

    current_time = 0
    service_sequence = []
    steps = []
    total_waiting_time = 0

    for appointment in sorted_appointments:
        waiting_time = current_time
        service_time = appointment["service_time"]

        steps.append({
            "queue_number": appointment["queue_number"],
            "name": appointment["name"],
            "appointment_time": appointment["appointment_time"],
            "waiting_time": waiting_time,
            "service_time": service_time
        })

        total_waiting_time += waiting_time
        current_time += service_time

        service_sequence.append(appointment)

    return {
        "algorithm": "SCAN",
        "direction": normalized_dir,
        "service_sequence": service_sequence,
        "steps": steps,
        "total_waiting_time": total_waiting_time,
        "average_waiting_time": (
            total_waiting_time / len(appointments)
            if appointments else 0
        )
    }


def display_scan_results(results: dict) -> None:
    print("\n--- SCAN (Appointment Time Scheduling) ---")
    print(f"Direction: {results['direction']}")

    print("\nService Sequence:")
    for appointment in results["service_sequence"]:
        print(
            f"Queue #{appointment['queue_number']} - "
            f"{appointment['name']} - "
            f"{appointment['appointment_time']}"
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
