from fcfs import get_disk_input


def get_max_cylinder_input(initial_head: int, requests: list[int]) -> int:
    """
    Prompts the user for the maximum cylinder used on the disk, ensuring it is
    at least as large as the initial head and any requested cylinder.
    """
    min_required = max([initial_head] + list(requests)) if requests else initial_head
    while True:
        try:
            max_cyl = int(
                input(f"Enter maximum cylinder used (minimum {min_required}): ").strip()
            )
            if max_cyl < min_required:
                print(f"Maximum cylinder must be at least {min_required}.")
                continue
            return max_cyl
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def run_scan(
    initial_head: int,
    requests: list[int],
    max_cylinder: int = 199,
    direction: str = "right",
) -> dict:
    
    normalized_dir = direction.strip().lower()
    if normalized_dir not in ("left", "right"):
        raise ValueError("Direction must be 'left' or 'right'.")

    min_required = max([initial_head] + list(requests)) if requests else initial_head
    if max_cylinder < min_required:
        raise ValueError(f"max_cylinder ({max_cylinder}) cannot be less than {min_required}.")

    current_head = initial_head
    service_sequence = [initial_head]
    steps = []
    total_movement = 0

    left_requests = sorted([r for r in requests if r < initial_head], reverse=True)
    right_requests = sorted([r for r in requests if r >= initial_head])

    def move_to(target: int) -> None:
        nonlocal current_head, total_movement
        if target == current_head:
            return
        movement = abs(target - current_head)
        steps.append((current_head, target, movement))
        total_movement += movement
        current_head = target
        service_sequence.append(target)

    if normalized_dir == "right":
        for req in right_requests:
            move_to(req)
        move_to(max_cylinder)
        for req in left_requests:
            move_to(req)
    else:
        for req in left_requests:
            move_to(req)
        move_to(0)
        for req in right_requests:
            move_to(req)

    return {
        "algorithm": "SCAN",
        "initial_head": initial_head,
        "request_queue": list(requests),
        "max_cylinder": max_cylinder,
        "direction": normalized_dir,
        "service_sequence": service_sequence,
        "steps": steps,
        "total_movement": total_movement,
    }


def display_scan_results(results: dict) -> None:

    print("\n--- SCAN (Elevator) ---")
    print(f"Initial Head Position : {results['initial_head']}")
    print(f"Request Queue         : {results['request_queue']}")
    print(f"Max Cylinder Used     : {results['max_cylinder']}")
    print(f"Initial Direction     : {results['direction']}")
    print(f"Service Sequence      : {' -> '.join(map(str, results['service_sequence']))}")
    print("\nMovement per Step:")
    for start, end, dist in results["steps"]:
        print(f"  {start} -> {end} : {dist} cylinders")
    print(f"\nTotal Head Movement   : {results['total_movement']} cylinders")


if __name__ == "__main__":
    head, queue = get_disk_input()
    max_cyl = get_max_cylinder_input(head, queue)
    display_scan_results(run_scan(head, queue, max_cylinder=max_cyl))
