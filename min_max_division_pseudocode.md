# MinMaxDivision — Pseudocode

```
def solution(K, M, A):
    low  = biggest single element
    high = sum of all elements
    while low < high:
        mid = middle of low and high
        if can_split(mid):
            high = mid
        else:
            low = mid + 1
    return low

def can_split(limit):
    blocks = 1
    current_sum = 0
    for each number x in A:
        if current_sum + x > limit:
            start a new block: blocks += 1, current_sum = x
        else:
            current_sum += x
    return blocks <= K
```
