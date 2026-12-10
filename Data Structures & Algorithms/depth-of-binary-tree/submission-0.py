# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def maxDepth(self, root: Optional[TreeNode]) -> int:    
        if root is None:
            return 0
        if root and root.left is None and root.right is None:
            return 1
        l1 = l2 = 0
        if root and  root.left:
            l1 = self.maxDepth(root.left)
        if root and root.right:
            l2 = self.maxDepth(root.right)
        return 1 + max(l1,l2)
    
        
            
        



