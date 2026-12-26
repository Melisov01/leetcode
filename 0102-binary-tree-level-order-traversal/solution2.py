# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if root is None:
            return []

        self.order = []

        queue = deque([root])

        while queue:
            size = len(queue)
            level = []

            for _ in range(size):
                leaving = queue.popleft()
                level.append(leaving.val)
                if leaving.left is not None:
                    queue.append(leaving.left)
                if leaving.right is not None:
                    queue.append(leaving.right)
            
            self.order.append(level)
        
        return self.order
        