import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        """
        like BFS with min heap, always measure the smallest edge first
        
        time: O(n * n * logn)
        space: O(n ** 2)
        """
        
        min_heap = [(0, 0)]
        visited = set()
        out = 0
        while len(visited) < len(points):
            dist, point = heapq.heappop(min_heap)
            if point in visited:
                continue
            visited.add(point)
            out += dist

            x1, y1 = points[point]
            for next_point in range(len(points)):
                if point == next_point: continue
                x2, y2 = points[next_point]
                new_dist = abs(x1 - x2) + abs(y1 - y2)
                heapq.heappush(min_heap, (new_dist, next_point))

        return out           
        

        
