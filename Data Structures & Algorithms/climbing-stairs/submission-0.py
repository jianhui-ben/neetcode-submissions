class Solution:
    
    def __init__(self):
        self.visited = {1: 1, 2: 2}
        
    def climbStairs(self, n: int) -> int:
        """
        n = 3

        how many way can reach n = 2 + how many ways can reach n = 1
        
        climbStairs(n) = climbStairs(n - 2) + climbStairs(n - 1)
        
        base case: 
        n = 1: 1
        n = 2: 2

        time: O(n)
        space: O(n)
        """
        if n in self.visited: return self.visited[n]
        cnt = self.climbStairs(n - 2) + self.climbStairs(n - 1)
        self.visited[n] = cnt
        return cnt