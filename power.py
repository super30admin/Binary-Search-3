class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        is_negative = n < 0
        power = -n if is_negative else n

        result = 1.0
        base = x

        while power > 0:
            if power % 2 == 1:
                result *= base
            base *= base
            power //= 2

        return 1.0 / result if is_negative else result