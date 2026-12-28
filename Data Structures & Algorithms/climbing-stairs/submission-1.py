class Solution:
    def climbStairs(self, n: int) -> int:
        # treat it like dfs, with caching, since there are really only 2 options
        cache = [-1] * n
        def dfs(i):
            if i >= n:
                return i == n # since 1 is true in python
            if cache[i] != -1:
                return cache[i]
            cache[i] =  dfs(i+1) + dfs(i+2)
            return cache[i]

        return dfs(0)
            
