# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(curr, l, r):
            if not curr:
                return True
            
            res = True if l < curr.val < r else False
        
            return res and dfs(curr.left, l, curr.val) and dfs(curr.right, curr.val, r)
        
        return dfs(root, -10e9, 10e9)
                