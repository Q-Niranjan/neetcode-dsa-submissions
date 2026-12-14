class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0

        adjMap = {i:[] for i in range(n)}
        for node,child in edges:
            adjMap[node].append(child)
            adjMap[child].append(node)
        visit = set()
        
        def dfs(node):
            visit.add(node)

            for child in adjMap[node]:
               if child not in visit:
                dfs(child)

        for node in range(n):
            if node not in visit:
                count+=1
                dfs(node)
    
        return count