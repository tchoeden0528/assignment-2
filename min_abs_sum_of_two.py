def solution(A):
    A.sort()
    left, right = 0, len(A) - 1
    best = float('inf')

    while left <= right:
        total = A[left] + A[right]
        best = min(best, abs(total))
        if total > 0:
            right -= 1
        elif total < 0:
            left += 1
        else:
            return 0

    return best
