class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges)!=n-1:return False

        adjMap = {i:[] for i in range(n)}
        for node,child in edges:
            adjMap[node].append(child)
            adjMap[child].append(node)
        visit = set()

        def dfs(node,parent):
            visit.add(node)

            for child in adjMap[node]:
                if child == parent:
                    continue
                if child in visit:
                    return False
                if not dfs(child,node):
                    return False
            return True
    
        if not dfs(0, -1):
            return False
        return len(visit)==n
                    