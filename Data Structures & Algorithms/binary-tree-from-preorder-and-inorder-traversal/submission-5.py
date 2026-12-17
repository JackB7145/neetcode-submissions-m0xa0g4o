# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        '''
        What is the logic?

        For every number preorder as the node, the left subtree consists of everything to the left of it in the in order, and the right is everything to right of it in the inorder

        Yes. But what precedure can I create

        iterate over the preorder. For every node in the preorder, find where it is in the inorder and build out a range map

        no 

        its almost like I should flip back and forth between the 2 patterns. 

        start at the root, preorder[0], and find its left and right. But how do we know what is the parent and what is the subtree


        right like 

        findPreOrder(range)

        findInOrder(num) -> findPreOrder(left range) + findPreOrder(right range)


        what would the preorder look like:

        You have a range you have tom build it. 

        You find the node within the range that appears first in the preorder. -> keeping track of a global counter of what has already been used? 

        and scan, find the first one and boom, then we go to find inOrder the number we found and repeat. 
        '''

        #The range given is of the preorder range. Actually wait, its fair to assume that the next cnt number is whats next... so we just need to find the next one
        
        def findInOrder(l, r):
            nonlocal cnt
            if l > r:          # empty inorder range means no subtree here
                return None

            val = preorder[cnt]
            cnt += 1
            idx = idx_map[val]
            node = TreeNode(val)
            node.left = findInOrder(l, idx - 1)
            node.right = findInOrder(idx + 1, r)
            return node

        idx_map = {v: i for i, v in enumerate(inorder)}
        cnt = 0
        return findInOrder(0, len(inorder) - 1)