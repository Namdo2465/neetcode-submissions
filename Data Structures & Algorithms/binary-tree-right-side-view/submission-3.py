# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([])
        queue.append(root)

        res = []
        while queue:
            last_node = TreeNode(0)
            level_size = len(queue)
            for _ in range(level_size):
                cur_node = queue.popleft()
                if cur_node.left:
                    queue.append(cur_node.left)
                if cur_node.right:
                    queue.append(cur_node.right)
                last_node = cur_node
        
            res.append(last_node.val)
        
        return res

            