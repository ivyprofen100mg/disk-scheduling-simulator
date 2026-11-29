from operator import itemgetter

from fcfs import run_fcfs
from scan import run_scan
from sstf import run_sstf

LINE = "=" * 62
THIN = "-" * 62


def parse_queue(text):
    parts = text.replace(",", " ").split()
    if not parts:
        raise ValueError("Request queue cannot be empty.")
    try:
        return [int(part) for part in parts]
    except ValueError:
        raise ValueError("Request queue must contain whole numbers only.")


def validate_inputs(head, queue, min_cylinder, max_cylinder):
    if min_cylinder >= max_cylinder:
        raise ValueError("Disk minimum must be less than disk maximum.")
    if not queue:
        raise ValueError("Request queue cannot be empty.")
    if not min_cylinder <= head <= max_cylinder:
        raise ValueError(
            f"Initial head {head} is outside the range "
            f"{min_cylinder} to {max_cylinder}."
        )
    for cylinder in queue:
        if not min_cylinder <= cylinder <= max_cylinder:
            raise ValueError(
                f"Cylinder {cylinder} is outside the range "
                f"{min_cylinder} to {max_cylinder}."
            )


def build_result(name, head, order, **extra):
    steps = []
    position = head
    total = 0
    for target in order:
        movement = abs(target - position)
        steps.append({"from": position, "to": target, "movement": movement})
        total += movement
        position = target
    return {
        "algorithm": name,
        "initial_head": head,
        "service_sequence": list(order),
        "steps": steps,
        "total_movement": total,
        **extra,
    }


def run_all(head, queue, min_cylinder, max_cylinder, direction):
    scan_order, boundary_step = run_scan(
        head, queue, min_cylinder, max_cylinder, direction
    )
    return [
        build_result("FCFS", head, run_fcfs(head, queue)),
        build_result("SSTF", head, run_sstf(head, queue)),
        build_result(
            "SCAN",
            head,
            scan_order,
            direction=direction.strip().lower(),
            boundary_step=boundary_step,
        ),
    ]


def best_results(results):
    lowest = min(results, key=itemgetter("total_movement"))["total_movement"]
    return [item for item in results if item["total_movement"] == lowest]


def display_result(result, queue):
    print()
    print(LINE)
    print(f"  {result['algorithm']} DISK SCHEDULING")
    print(LINE)
    print(f"Initial Head     : {result['initial_head']}")
    print(f"Request Queue    : {', '.join(map(str, queue))}")
    if "direction" in result:
        print(f"SCAN Direction   : {result['direction']}")
    print(f"Service Sequence : {', '.join(map(str, result['service_sequence']))}")
    print()
    print(f"{'Step':<6}{'From':>8}{'To':>8}{'Movement':>12}   Note")
    print(THIN)
    for number, step in enumerate(result["steps"], start=1):
        note = ""
        if result.get("boundary_step") == number - 1:
            note = "Disk boundary reached"
        print(
            f"{number:<6}{step['from']:>8}{step['to']:>8}"
            f"{step['movement']:>12}   {note}"
        )
    print(THIN)
    print(f"Total Head Movement: {result['total_movement']} cylinders")


def display_comparison(results):
    print()
    print(LINE)
    print("  ALGORITHM COMPARISON")
    print(LINE)
    print(f"{'Algorithm':<14}{'Total Head Movement':>24}")
    print(THIN)
    for result in results:
        print(f"{result['algorithm']:<14}{result['total_movement']:>18} cylinders")
    print(THIN)
    winners = best_results(results)
    names = " and ".join(item["algorithm"] for item in winners)
    print(
        f"Lowest total head movement: {names} "
        f"({winners[0]['total_movement']} cylinders)"
    )


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Enter a whole number.")


def read_queue(prompt):
    while True:
        try:
            return parse_queue(input(prompt))
        except ValueError as error:
            print(error)


def read_direction(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("left", "right"):
            return value
        print("Enter 'left' or 'right'.")


def collect_settings():
    print("\nEnter simulation inputs")
    print("-" * 30)
    while True:
        min_cylinder = read_int("Disk minimum cylinder: ")
        max_cylinder = read_int("Disk maximum cylinder: ")
        head = read_int("Initial head position: ")
        queue = read_queue("Request queue (separate with spaces or commas): ")
        direction = read_direction("Initial SCAN direction (left/right): ")
        try:
            validate_inputs(head, queue, min_cylinder, max_cylinder)
        except ValueError as error:
            print(f"\nInput error: {error}\nPlease enter the values again.\n")
            continue
        return {
            "head": head,
            "queue": queue,
            "min": min_cylinder,
            "max": max_cylinder,
            "direction": direction,
        }


def show_menu():
    print()
    print(LINE)
    print("  DISK SCHEDULING SIMULATOR")
    print(LINE)
    print("1. Enter / change inputs")
    print("2. FCFS")
    print("3. SSTF")
    print("4. SCAN (Elevator)")
    print("5. Compare Algorithms")
    print("6. Open Graphical Interface")
    print("7. Exit")


def main():
    settings = None
    while True:
        show_menu()
        choice = input("\nSelect option: ").strip()

        if choice == "7":
            print("\nThank you for using the Disk Scheduling Simulator.")
            break

        if choice == "1":
            settings = collect_settings()
            print("\nInputs saved.")
            continue

        if choice == "6":
            from gui import launch_gui
            launch_gui()
            continue

        if choice not in ("2", "3", "4", "5"):
            print("Invalid option. Choose 1 to 7.")
            continue

        if settings is None:
            print("\nNo inputs yet. Please enter them first.")
            settings = collect_settings()

        results = run_all(
            settings["head"],
            settings["queue"],
            settings["min"],
            settings["max"],
            settings["direction"],
        )

        if choice == "5":
            for result in results:
                display_result(result, settings["queue"])
            display_comparison(results)
        else:
            selected = results[int(choice) - 2]
            display_result(selected, settings["queue"])


if __name__ == "__main__":
    main()
