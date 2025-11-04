class Solution:
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False
        return (n & (n - 1)) == 0


if __name__ == "__main__":
    s = Solution()
    print(s.isPowerOfTwo(1))   # True (2^0 = 1)
    print(s.isPowerOfTwo(16))  # True (2^4 = 16)
    print(s.isPowerOfTwo(3))   # False
