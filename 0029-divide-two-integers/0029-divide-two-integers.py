class Solution:
    def divide(self, x: int, y: int) -> int:
        if (x == -2147483648 and y == -1): return 2147483647
        a, b, res = abs(x), abs(y), 0
        for i in range(32)[::-1]:
            if (a >> i) - b >= 0:
                res += 1 << i
                a -= b << i
        return res if (x > 0) == (y > 0) else -res