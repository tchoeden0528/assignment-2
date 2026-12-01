def solution(K, M, A):
    def can_split(limit):
        blocks, current = 1, 0
        for x in A:
            if current + x > limit:
                blocks += 1
                current = x
            else:
                current += x
        return blocks <= K

    low, high = max(A), sum(A)
    while low < high:
        mid = (low + high) // 2
        if can_split(mid):
            high = mid
        else:
            low = mid + 1
    return low
