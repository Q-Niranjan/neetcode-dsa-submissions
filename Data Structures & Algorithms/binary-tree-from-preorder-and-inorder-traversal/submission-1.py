# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        index = {}
        for i in range(len(inorder)):
            index[inorder[i]] = i
        self.pre_index = 0
        return self._build(preorder,index,0,len(inorder)-1)

    def _build(self,preorder,index,left,right):
        if left>right:
            return None

        root_val = preorder[self.pre_index]
        root = TreeNode(root_val)
        self.pre_index +=1
        mid = index[root_val]

        root.left = self._build(
            preorder,index,left,mid-1
        )
        root.right = self._build(
            preorder,index,mid+1,right
        )

        return root

        