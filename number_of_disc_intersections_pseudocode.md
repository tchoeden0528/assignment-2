# NumberOfDiscIntersections — Pseudocode

```
def solution(A):
    starts = sorted list of (J - A[J]) for every disc
    ends   = sorted list of (J + A[J]) for every disc
    count = 0
    e = 0
    for each index i and start s in starts:
        while there are ends left and ends[e] < s:
            e += 1
        count += i - e
        if count > 10,000,000:
            return -1
    return count
```
