
from fcfs import get_disk_input


def run_sstf(initial_head: int, requests: list[int]) -> dict:
    
    remaining = list(requests)
    current_head = initial_head
    service_sequence = [initial_head]
    steps = []
    total_movement = 0

    while remaining:
        closest = min(remaining, key=lambda req: abs(req - current_head))
        remaining.remove(closest)

        movement = abs(closest - current_head)
        steps.append((current_head, closest, movement))
        total_movement += movement
        current_head = closest
        service_sequence.append(closest)

    return {
        "algorithm": "SSTF",
        "initial_head": initial_head,
        "request_queue": list(requests),
        "service_sequence": service_sequence,
        "steps": steps,
        "total_movement": total_movement,
    }


def display_sstf_results(results: dict) -> None:

    print("\n--- SSTF (Shortest Seek Time First) ---")
    print(f"Initial Head Position : {results['initial_head']}")
    print(f"Request Queue         : {results['request_queue']}")
    print(f"Service Sequence      : {' -> '.join(map(str, results['service_sequence']))}")
    print("\nMovement per Step:")
    for start, end, dist in results["steps"]:
        print(f"  {start} -> {end} : {dist} cylinders")
    print(f"\nTotal Head Movement   : {results['total_movement']} cylinders")


if __name__ == "__main__":
    head, queue = get_disk_input()
    display_sstf_results(run_sstf(head, queue))