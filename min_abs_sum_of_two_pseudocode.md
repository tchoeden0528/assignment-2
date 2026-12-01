# MinAbsSumOfTwo — Pseudocode

```
def solution(A):
    sort A ascending
    left  = first index
    right = last index
    best  = a huge number

    while left <= right:
        total = A[left] + A[right]
        best  = smaller of best and abs(total)

        if total > 0:
            move right one step left
        elif total < 0:
            move left one step right
        else:
            return 0
    return best
```
