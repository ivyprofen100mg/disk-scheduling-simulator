def run_scan(head, queue, min_cylinder, max_cylinder, direction="right"):
    direction = direction.strip().lower()
    if direction not in ("left", "right"):
        raise ValueError("Direction must be 'left' or 'right'.")

    if direction == "right":
        first = sorted(value for value in queue if value >= head)
        second = sorted((value for value in queue if value < head), reverse=True)
        boundary = max_cylinder
    else:
        first = sorted((value for value in queue if value <= head), reverse=True)
        second = sorted(value for value in queue if value > head)
        boundary = min_cylinder

    order = [*first]
    boundary_step = None
    if second:
        last = order[-1] if order else head
        if last != boundary:
            boundary_step = len(order)
            order.append(boundary)
        order.extend(second)

    return order, boundary_step
