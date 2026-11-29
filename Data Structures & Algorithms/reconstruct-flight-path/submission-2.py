# from collections import defaultdict, Counter
# class Solution:
#     def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # # backtracking as the solution to traverse all the
        # # possibilities
        
        # # time: O(V!)
        # # space: O(E + V)
        
        # ## create a adjacency list + hashmap to store available tickets
        # graph = defaultdict(set)
        # available_tickets = Counter([(a, b) for a, b in tickets])
        # # print(graph)
        # # print(available_tickets)
        # for a, b in tickets:
        #     graph[a].add(b)

        # for fr, tos in graph.items():
        #     graph[fr] = sorted(tos)
        
        # def backtracking(cur_path, available_tickets):

        #     if len(cur_path) == len(tickets) + 1:
        #         return cur_path
        #     cur_stop = cur_path[-1]
        #     for next_stop in graph[cur_stop]:
        #         if available_tickets[(cur_stop, next_stop)] > 0:
        #             available_tickets[(cur_stop, next_stop)] -= 1

        #             cur_path.append(next_stop)
        #             out = backtracking(cur_path, available_tickets)
        #             if out: return out
        #             cur_path.pop()
        #             available_tickets[(cur_stop, next_stop)] += 1
        #     return None

        # return backtracking(["JFK"], available_tickets)

from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        # Sort in reverse so .pop() removes the smallest lexical airport in O(1)
        for a, b in sorted(tickets, reverse=True):
            graph[a].append(b)
            
        route = []
        def dfs(airport):
            while graph[airport]:
                dfs(graph[airport].pop())
            route.append(airport)
            
        dfs("JFK")
        return route[::-1]
