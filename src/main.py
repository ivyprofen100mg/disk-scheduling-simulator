

from fcfs import display_fcfs_results, get_disk_input, run_fcfs
from scan import display_scan_results, get_max_cylinder_input, run_scan
from sstf import display_sstf_results, run_sstf


def compare_algorithms(results_list: list[dict]) -> None:

    print("\n=== Summary Comparison ===")
    print(f"{'Algorithm':<12} | {'Total Movement':<18} | Service Sequence")
    print("-" * 80)
    for res in results_list:
        seq = " -> ".join(map(str, res["service_sequence"]))
        print(f"{res['algorithm']:<12} | {str(res['total_movement']) + ' cylinders':<18} | {seq}")

    best = min(results_list, key=lambda r: r["total_movement"])
    print(f"\nLowest Head Movement: {best['algorithm']} ({best['total_movement']} cylinders)")


def main() -> None:
    
    while True:
        print("\n=== Disk Scheduling Simulator ===")
        head, queue = get_disk_input()
        max_cyl = get_max_cylinder_input(head, queue)

        fcfs_res = run_fcfs(head, queue)
        sstf_res = run_sstf(head, queue)
        scan_res = run_scan(head, queue, max_cylinder=max_cyl, direction="right")

        display_fcfs_results(fcfs_res)
        display_sstf_results(sstf_res)
        display_scan_results(scan_res)
        compare_algorithms([fcfs_res, sstf_res, scan_res])

        again = input("\nRun another simulation? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Exiting Disk Scheduling Simulator.")
            break


if __name__ == "__main__":
    main()