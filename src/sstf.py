def run_sstf(head, queue):
    remaining = list(queue)
    position = head
    order = []
    while remaining:
        nearest = 0
        for index in range(1, len(remaining)):
            if abs(remaining[index] - position) < abs(remaining[nearest] - position):
                nearest = index
        position = remaining.pop(nearest)
        order.append(position)
    return order
