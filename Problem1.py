# PROBLEM 50. POW (X,N)
# TIME COMPLEXITY: O(log N) where N is the value of n in the problem
# SPACE COMPLEXITY: O(1)

class Solution:
    def myPow(self, x: float, n: int) -> float:
        exp=abs(n)
        base=x
        result=1.0
        while exp>0:
            if exp%2==1:
                result*=base
            base*=base
            exp=exp//2
        return result if n>0 else 1/result