def minimum_buckets(hamsters: str) -> int:
    n = len(hamsters)
    arr = list(hamsters)
    buckets = 0

    for i in range(n):
        if arr[i] != 'H':
            continue

        # Already fed by a bucket to the left
        if i > 0 and arr[i - 1] == 'B':
            continue

        # Prefer placing a bucket to the right so it can also cover the next hamster
        if i + 1 < n and arr[i + 1] == '.':
            arr[i + 1] = 'B'
            buckets += 1
        elif i > 0 and arr[i - 1] == '.':
            arr[i - 1] = 'B'
            buckets += 1
        else:
            return -1

    return buckets