import heapq
from collections import defaultdict
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        """
        BFS from the src
        in the min heap, save(cost_so_far, cnt_stop_so_far, cur_stop)
        
        check if cur_stop == dst: yes then just return cost_so_far
        no then check the possible next_stops from the cur_stop
        
        then add (cost_so_far + new_cost, cnt_stop_so_far + 1, next_stops)
        only if cnt_stop_so_far < k

        time: O(E + k * (V * log V))
        space: O(E + V)
        """
        
        ## create an adjacency graph
        
        graph = [[] for _ in range(n)]
        for from_lc, to_lc, price in flights:
            graph[from_lc].append((to_lc, price))

        visited = [float("inf") for _ in range(n)]
        min_heap = [(0, -1, src)]
        while min_heap:
            cur_cost, cur_stop_cnt, cur_stop = heapq.heappop(min_heap)
            if cur_stop == dst:
                return cur_cost

            if cur_stop_cnt >= k or visited[cur_stop] <= cur_stop_cnt: continue
            visited[cur_stop] = cur_stop_cnt
            for next_stop, next_stop_cost in graph[cur_stop]:
                heapq.heappush(min_heap, (cur_cost + next_stop_cost, cur_stop_cnt + 1, next_stop))
        
        return -1
                
        
