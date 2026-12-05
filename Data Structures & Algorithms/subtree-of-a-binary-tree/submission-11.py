# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p, q):
            if not p and not q:
                return True
            
            if not p and q or not q and p:
                return False
            
            return p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        
        def dfs(curr):
            if not curr:
                return False

            return isSameTree(curr, subRoot) or dfs(curr.left) or dfs(curr.right)
        
        return dfs(root)