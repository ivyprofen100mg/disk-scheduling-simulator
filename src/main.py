from datetime import datetime

from fcfs import run_fcfs, display_fcfs_results
from sstf import run_sstf, display_sstf_results
from scan import run_scan, display_scan_results


def get_resident_input(queue_number: int) -> dict:

    print(f"\n--- Resident Registration #{queue_number} ---")

    while True:
        name = input("Enter resident name: ").strip()
        if name:
            break
        print("Resident name cannot be empty.")

    while True:
        resident_id = input("Enter Barangay ID/Reference Number: ").strip()
        if resident_id:
            break
        print("Reference number cannot be empty.")

    purposes = {
        "1": ("Barangay Clearance", 5),
        "2": ("Certificate of Residency", 10),
        "3": ("Certificate of Indigency", 15),
        "4": ("Barangay ID", 10),
        "5": ("Other Transactions", 20)
    }

    print("\nAppointment Purpose:")
    for key, (purpose, duration) in purposes.items():
        print(f"{key}. {purpose} - {duration} minutes")

    while True:
        choice = input("Select transaction (1-5): ").strip()

        if choice in purposes:
            purpose, service_time = purposes[choice]
            break

        print("Invalid selection. Please choose 1-5.")

    while True:
        appointment_date = input(
            "Enter appointment date (YYYY-MM-DD): "
        ).strip()

        try:
            datetime.strptime(appointment_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format.")

    while True:
        appointment_time = input(
            "Enter appointment time (HH:MM, 24-hour format): "
        ).strip()

        try:
            parsed_time = datetime.strptime(
                appointment_time, "%H:%M"
            )
            appointment_minutes = (
                parsed_time.hour * 60 + parsed_time.minute
            )
            break
        except ValueError:
            print("Invalid time format.")

    return {
        "queue_number": queue_number,
        "name": name,
        "resident_id": resident_id,
        "purpose": purpose,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time,
        "appointment_minutes": appointment_minutes,
        "service_time": service_time,
        "status": "Waiting"
    }


def display_queue_ticket(appointment: dict) -> None:

    print("\n===================================")
    print("       BARANGAY QUEUE TICKET")
    print("===================================")
    print(f"Queue Number     : {appointment['queue_number']}")
    print(f"Resident Name    : {appointment['name']}")
    print(f"Reference Number : {appointment['resident_id']}")
    print(f"Purpose          : {appointment['purpose']}")
    print(f"Appointment Date : {appointment['appointment_date']}")
    print(f"Appointment Time : {appointment['appointment_time']}")
    print(f"Estimated Time   : {appointment['service_time']} minutes")
    print(f"Status           : {appointment['status']}")
    print("===================================")
    print("Please wait for your queue number.")
    print("===================================")


def compare_algorithms(results_list: list[dict]) -> None:

    print("\n========== ALGORITHM COMPARISON ==========")

    print(
        f"{'Algorithm':<12} | "
        f"{'Total Waiting':<18} | "
        f"{'Average Waiting'}"
    )

    print("-" * 65)

    for result in results_list:
        print(
            f"{result['algorithm']:<12} | "
            f"{str(result['total_waiting_time']) + ' min':<18} | "
            f"{result['average_waiting_time']:.2f} min"
        )

    best = min(
        results_list,
        key=lambda result: result["total_waiting_time"]
    )

    print("\nLowest Total Waiting Time:")
    print(
        f"{best['algorithm']} - "
        f"{best['total_waiting_time']} minutes"
    )


def display_registered_residents(appointments: list[dict]) -> None:

    print("\n========== REGISTERED RESIDENTS ==========")

    for appointment in appointments:
        print(
            f"\nQueue #{appointment['queue_number']}"
            f"\nName: {appointment['name']}"
            f"\nPurpose: {appointment['purpose']}"
            f"\nDate: {appointment['appointment_date']}"
            f"\nTime: {appointment['appointment_time']}"
            f"\nStatus: {appointment['status']}"
        )


def main() -> None:

    queue_number = 1

    while True:

        print("\n========================================")
        print(" BARANGAY APPOINTMENT AND QUEUE SYSTEM")
        print("========================================")

        appointments = []

        while True:
            try:
                total_residents = int(
                    input("\nEnter number of residents to register: ")
                )

                if total_residents > 0:
                    break

                print("Please enter at least one resident.")

            except ValueError:
                print("Invalid input. Enter a whole number.")

        for _ in range(total_residents):

            appointment = get_resident_input(queue_number)

            appointments.append(appointment)

            display_queue_ticket(appointment)

            queue_number += 1

        display_registered_residents(appointments)

        print("\n========== SCHEDULING RESULTS ==========")

        fcfs_results = run_fcfs(appointments)
        sstf_results = run_sstf(appointments)
        scan_results = run_scan(
            appointments,
            direction="right"
        )

        display_fcfs_results(fcfs_results)
        display_sstf_results(sstf_results)
        display_scan_results(scan_results)

        compare_algorithms([
            fcfs_results,
            sstf_results,
            scan_results
        ])

        again = input(
            "\nRegister another batch? (y/n): "
        ).strip().lower()

        if again not in ("y", "yes"):
            print("\nThank you for using the Barangay Queue System!")
            break


if __name__ == "__main__":
    main()
