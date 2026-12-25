# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        self.order = []

        def trackOrder(root, level):
            if root is None:
                return
            
            if len(self.order) == level:
                self.order.append([])
            
            self.order[level].append(root.val)
            
            left = trackOrder(root.left, level +1)
            right = trackOrder(root.right, level + 1)

        trackOrder(root, 0)
        return self.order
        