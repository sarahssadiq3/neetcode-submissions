class Solution:
    def fib(self, n: int) -> int:
        def fib_memo(n:int, memo={}):
            if n in memo:
                return memo[n]
            if n <= 1:
                return n
            memo[n] = fib_memo(n-1) + fib_memo(n-2)
            return memo[n]
        return fib_memo(n)
