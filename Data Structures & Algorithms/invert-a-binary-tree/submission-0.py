# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def invert(root):
            if not root.left or not root.right:
                return root
            l = invert(root.left)
            r = invert(root.right)
            root.left = r
            root.right = l
            return root
        
        return invert(root) if root else root
        