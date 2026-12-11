# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def depth(start):
            if not start:
                return 0
            left = depth(start.left)
            right = depth(start.right)       
            if -1 in [left,right] or abs(left - right) > 1:
                return -1
            return max( left, right) + 1

        return False if depth(root) == -1 else True