# Triangle — Pseudocode

```
function solution(A):
    sort A ascending
    N = length of A

    for i from 0 to N - 3:
        if A[i] + A[i+1] > A[i+2] then
            return 1
    return 0
```
