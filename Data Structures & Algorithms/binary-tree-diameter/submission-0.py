# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def depth(node):
            if not node:
                return 0
            return max( depth(node.left) , depth(node.right) ) + 1
        def diam(node):
            if not node: return 0
            return max( depth(node), 
            depth(node.left) + depth(node.right) + 1, 
            diam(node.left),
            diam(node.right))
        return diam(root) - 1