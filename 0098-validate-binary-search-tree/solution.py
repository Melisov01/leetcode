# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def check(node, low, high):
            if node is None:
                return True
            
            if node.val <= low:
                return False
            
            if node.val >= high:
                return False
            
            left = check(node.left, low, node.val)
            right = check(node.right, node.val, high)
            return left and right

        return check(root, float("-inf"), float("inf"))