def solution(A):
    N = len(A)
    starts = sorted(j - A[j] for j in range(N))
    ends = sorted(j + A[j] for j in range(N))

    count = 0
    e = 0
    for i, s in enumerate(starts):
        while e < N and ends[e] < s:
            e += 1
        count += i - e
        if count > 10_000_000:
            return -1
    return count
