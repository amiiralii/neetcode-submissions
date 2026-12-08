# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def depth(tree):
            if not tree:
                return 0
            return max(depth(tree.left), depth(tree.right)) + 1
        return depth(root)