# Disk Scheduling Algorithms Backend
# This file contains Python functions for various disk scheduling algorithms.
# Each function takes a list of disk requests and the current head position.
# Disk size is 200 (cylinders 0 to 199).
# Returns: (total_head_movement, sequence_of_head_movement)

def fcfs(requests, head):
    """
    First Come First Served (FCFS) Disk Scheduling Algorithm.
    Processes requests in the order they arrive.
    """
    sequence = [head]
    total_movement = 0
    current = head
    for req in requests:
        movement = abs(req - current)
        total_movement += movement
        current = req
        sequence.append(current)
    return total_movement, sequence

def sstf(requests, head):
    """
    Shortest Seek Time First (SSTF) Disk Scheduling Algorithm.
    Always services the request closest to the current head position.
    """
    requests = requests.copy()  # Work on a copy to avoid modifying original
    sequence = [head]
    total_movement = 0
    current = head
    while requests:
        # Find the closest request
        closest = min(requests, key=lambda x: abs(x - current))
        movement = abs(closest - current)
        total_movement += movement
        current = closest
        sequence.append(current)
        requests.remove(closest)
    return total_movement, sequence

def scan(requests, head):
    """
    SCAN (Elevator) Disk Scheduling Algorithm.
    Moves in one direction (towards higher cylinders), services requests,
    then reverses direction.
    Assumes starting direction towards higher cylinders.
    """
    requests = sorted(set(requests))  # Remove duplicates and sort
    higher = [r for r in requests if r >= head]
    lower = sorted([r for r in requests if r < head], reverse=True)  # Descending
    sequence = [head] + higher + lower
    total_movement = 0
    current = head
    for pos in sequence[1:]:
        movement = abs(pos - current)
        total_movement += movement
        current = pos
    return total_movement, sequence

def cscan(requests, head):
    """
    Circular SCAN (CSCAN) Disk Scheduling Algorithm.
    Moves towards higher cylinders, services requests, then jumps to cylinder 0
    and continues towards higher.
    """
    requests = sorted(set(requests))
    higher = [r for r in requests if r >= head]
    lower = [r for r in requests if r < head]
    sequence = [head] + higher + lower
    total_movement = 0
    current = head
    # Service higher requests
    for pos in higher:
        movement = abs(pos - current)
        total_movement += movement
        current = pos
    # Move to cylinder 199
    movement = abs(199 - current)
    total_movement += movement
    # Jump to cylinder 0
    total_movement += 199  # From 199 to 0
    current = 0
    # Service lower requests
    for pos in lower:
        movement = abs(pos - current)
        total_movement += movement
        current = pos
    return total_movement, sequence

def look(requests, head):
    """
    LOOK Disk Scheduling Algorithm.
    Similar to SCAN, but only goes as far as the farthest request in the direction.
    Assumes starting direction towards higher cylinders.
    """
    requests = sorted(set(requests))
    higher = [r for r in requests if r >= head]
    lower = sorted([r for r in requests if r < head], reverse=True)
    sequence = [head] + higher + lower
    total_movement = 0
    current = head
    for pos in sequence[1:]:
        movement = abs(pos - current)
        total_movement += movement
        current = pos
    return total_movement, sequence

def clook(requests, head):
    """
    Circular LOOK (CLOOK) Disk Scheduling Algorithm.
    Similar to CSCAN, but only goes to the farthest request, then jumps to the
    nearest in the other direction.
    """
    requests = sorted(set(requests))
    higher = [r for r in requests if r >= head]
    lower = [r for r in requests if r < head]
    sequence = [head] + higher + lower
    total_movement = 0
    current = head
    for pos in sequence[1:]:
        movement = abs(pos - current)
        total_movement += movement
        current = pos
    return total_movement, sequence
