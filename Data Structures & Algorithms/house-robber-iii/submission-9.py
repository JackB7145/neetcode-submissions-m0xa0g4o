# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        '''
        Return the max of taking the current versus not taking the current

        but I don't think we need to diverge for every state. for 2^n. I feel like we can prune some case here leveraging the
        house robber logic in dp. Where we keep track of 2 states and slowly move over one by one understanding that

        in 1, 2, 3 that we really only care about 1+3 or 2, we don't need both 

        lets start with brute force and then brainstorm. 


        '''

        
        def dfs(node):
            if not node:
                return (0, 0)          # (rob this node, skip this node)
            l = dfs(node.left)
            r = dfs(node.right)
            rob = node.val + l[1] + r[1]     # children must be skipped
            skip = max(l) + max(r)           # children are free to choose
            return (rob, skip)

        return max(dfs(root))