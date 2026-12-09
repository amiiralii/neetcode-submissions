# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def depth(node):
            if node:
                return 0
            l, r = depth(node.left), depth(node.right)
            if l == False or r == False: return False
            if abs(l - r) > 1:
                return False
            return 1 + max(l, r)
        return False if depth(root) == False else True 