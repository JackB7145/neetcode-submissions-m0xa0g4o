# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        res = None
        def traverse(curr):
            nonlocal cnt, res
            if not curr or cnt > k:
                return
            
            traverse(curr.left)
            cnt += 1
            if cnt == k:
                res = curr.val
                cnt += 1
            
            traverse(curr.right)
        
        traverse(root)

        return res


