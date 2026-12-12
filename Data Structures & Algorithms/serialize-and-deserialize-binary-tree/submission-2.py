# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        data = ""
        q = collections.deque()
        q.append(root)
        while q:
            qLen = len(q)
            for i in range(qLen):
                node = q.popleft()
                if node:
                    data += str(node.val)+','
                    q.append(node.left)
                    q.append(node.right)
                else:
                    data += "#"+','
        return data

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        values=data.split(',')
        if values[0]=='#':
            return None
        
        root = TreeNode(int(values[0]))
        q = collections.deque([root])
        i = 1

        while q and i<len(values):
            curr = q.popleft()

            # left child
            if values[i] == '#':
                curr.left = None
            else:
                curr.left = TreeNode(int(values[i]))
                q.append(curr.left)
            
            i+=1
            # Right child
            if i<len(values):
                if values[i]=='#':
                    curr.right = None
                else:
                    curr.right = TreeNode(int(values[i]))
                    q.append(curr.right)
            
            i+=1
        return root
