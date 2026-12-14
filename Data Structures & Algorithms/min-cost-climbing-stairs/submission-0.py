class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        """
        1D DP:
        have an array where arr[i] = the min cost to reach the ith floor
        arr[0] = 0
        arr[1] = cost[0]
        arr[2] = cost[0]
        arr[3] = min(arr[1] + cost[1], arr[2] + cost[2])

        arr[i] = min(arr[i - 2] + cost[i - 2], arr[i - 1] + cost[i - 1])
        arr[2] = min(arr[0] + cost[0], arr[1] + cost[1])
        """
        arr = [None for _ in range(len(cost) + 1)]
        arr[0] = 0
        arr[1] = 0
        arr[2] = min(cost[0], cost[1])
        for i in range(3, len(arr)):
            arr[i] = min(arr[i - 2] + cost[i - 2], arr[i - 1] + cost[i - 1])

        return arr[-1]        