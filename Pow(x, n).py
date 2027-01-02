#Problem 1

#  If n is 0, we return 1 since anything to the power 0 is 1.
# We compute half the power recursively and square it.
# If n is odd, we multiply once more by x or 1/x depending on its sign.

#T: O(logn)
#S: O(logn)

class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(x, n):
            if x == 0:
                return 0

            if n == 0:
                return 1

            half = helper(x, n//2)

            if n % 2 == 0:
                return half * half

            if n % 2 != 0:
                return half * half * x

        if n < 0:
            x = 1 / x
            n = -n
        return helper(x, n)