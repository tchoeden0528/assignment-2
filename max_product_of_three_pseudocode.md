# MaxProductOfThree — Pseudocode

```
function solution(A):
    sort A in ascending order
    top_three = A[-1] * A[-2] * A[-3]
    two_negs  = A[0] * A[1] * A[-1]
    return max(top_three, two_negs)
```
