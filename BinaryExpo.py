
class Solution:
    def myPow(self, x: float, n: int) -> float:

        # If the exponent is negative, take the reciprocal.
        if n < 0:
            x = 1 / x
            n = -n

        result = 1

        # Multiply only when the current exponent is odd.
        while n > 0:
            if n % 2 == 1:
                result *= x

            # Square x and divide the exponent by 2.
            x *= x
            n //= 2

        return result


# Time Complexity: O(log n) because we divide the exponent by 2
# in every iteration.
#
# Space Complexity: O(1) because we only use a few variables.
