# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        '''
        I can leverage the binary search tree peice by checking how the value compares to zone in on p and q.

        I'm unsure if my dfs with a target should search for both separetely, but I also don't want to store anyhing in a set and find all the parents yk


        '''
        if root.val < p.val and root.val < q.val:
            ans = self.lowestCommonAncestor(root.right, p, q)

        elif root.val > p.val and root.val > q.val:
            ans = self.lowestCommonAncestor(root.left, p, q)

        else:
            ans = root

        return ans





        