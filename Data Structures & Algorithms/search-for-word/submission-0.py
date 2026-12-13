class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False
    def addWord(self,word:str):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        root = TrieNode()
        root.addWord(word)

        ROWS,COLS = len(board),len(board[0])
        visit= set()

        def dfs(r,c,node):
            if (r<0 or c<0 or r==ROWS or c==COLS or board[r][c] not in node.children or (r,c) in visit):
                return False
            
            visit.add((r,c))
            node = node.children[board[r][c]]
            if node.endOfWord:
                return True
            found = (
                dfs(r+1,c,node) or
                dfs(r-1,c,node) or 
                dfs(r,c+1,node) or 
                dfs(r,c-1,node)
                )
            
            visit.remove((r,c))
            return found


        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,root):
                    return True
        
        return False

        