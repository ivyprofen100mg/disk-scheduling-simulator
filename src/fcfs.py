


def run_fcfs(initial_head: int, requests: list[int]) -> dict:
    
    current_head = initial_head
    service_sequence = [initial_head]
    steps = []
    total_movement = 0

    for request in requests:
        movement = abs(request - current_head)
        steps.append((current_head, request, movement))
        total_movement += movement
        current_head = request
        service_sequence.append(request)

    return {
        "algorithm": "FCFS",
        "initial_head": initial_head,
        "request_queue": list(requests),
        "service_sequence": service_sequence,
        "steps": steps,
        "total_movement": total_movement,
    }


def display_fcfs_results(results: dict) -> None:
   
    print("\n--- FCFS (First Come, First Served) ---")
    print(f"Initial Head Position : {results['initial_head']}")
    print(f"Request Queue         : {results['request_queue']}")
    print(f"Service Sequence      : {' -> '.join(map(str, results['service_sequence']))}")
    print("\nMovement per Step:")
    for start, end, dist in results["steps"]:
        print(f"  {start} -> {end} : {dist} cylinders")
    print(f"\nTotal Head Movement   : {results['total_movement']} cylinders")


def get_disk_input() -> tuple[int, list[int]]:
    
    while True:
        try:
            initial_head = int(input("Enter initial head position: ").strip())
            if initial_head < 0:
                print("Initial head position must be 0 or greater.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    while True:
        raw_queue = input("Enter request queue (space- or comma-separated): ").strip()
        if not raw_queue:
            print("Request queue cannot be empty.")
            continue

        tokens = raw_queue.replace(",", " ").split()
        try:
            requests = [int(token) for token in tokens]
            if any(req < 0 for req in requests):
                print("Cylinder requests must be 0 or greater.")
                continue
            return initial_head, requests
        except ValueError:
            print("Invalid input. Please enter integers separated by spaces or commas.")


if __name__ == "__main__":
    head, queue = get_disk_input()
    display_fcfs_results(run_fcfs(head, queue))
