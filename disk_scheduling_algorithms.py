# Disk Scheduling Algorithms Backend
# Supports FCFS, SSTF, SCAN, CSCAN, LOOK, CLOOK
# SCAN & LOOK support direction (left / right)

def fcfs(requests, head):
    sequence = [head]
    total = 0
    current = head
    for r in requests:
        total += abs(r - current)
        current = r
        sequence.append(current)
    return total, sequence


def sstf(requests, head):
    reqs = requests.copy()
    sequence = [head]
    total = 0
    current = head

    while reqs:
        closest = min(reqs, key=lambda x: abs(x - current))
        total += abs(closest - current)
        current = closest
        sequence.append(current)
        reqs.remove(closest)

    return total, sequence


def scan(requests, head, direction="right"):
    requests = sorted(set(requests))
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    sequence = [head]

    if direction == "right":
        sequence += sorted(right)
        sequence += sorted(left, reverse=True)
    else:
        sequence += sorted(left, reverse=True)
        sequence += sorted(right)

    total = 0
    current = head
    for pos in sequence[1:]:
        total += abs(pos - current)
        current = pos

    return total, sequence


def cscan(requests, head, disk_size=199):
    requests = sorted(set(requests))
    right = [r for r in requests if r >= head]
    left = [r for r in requests if r < head]

    sequence = [head] + right + left

    total = 0
    current = head

    for r in right:
        total += abs(r - current)
        current = r

    total += abs(disk_size - current)
    total += disk_size
    current = 0

    for r in left:
        total += abs(r - current)
        current = r

    return total, sequence


def look(requests, head, direction="right"):
    requests = sorted(set(requests))
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    sequence = [head]

    if direction == "right":
        sequence += sorted(right)
        sequence += sorted(left, reverse=True)
    else:
        sequence += sorted(left, reverse=True)
        sequence += sorted(right)

    total = 0
    current = head
    for pos in sequence[1:]:
        total += abs(pos - current)
        current = pos

    return total, sequence


def clook(requests, head):
    requests = sorted(set(requests))
    right = [r for r in requests if r >= head]
    left = [r for r in requests if r < head]

    sequence = [head] + right + left

    total = 0
    current = head
    for pos in sequence[1:]:
        total += abs(pos - current)
        current = pos

    return total, sequence
